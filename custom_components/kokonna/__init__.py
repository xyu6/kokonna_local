"""The Kokonna integration."""

from __future__ import annotations

import asyncio
import logging
from datetime import timedelta

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import Platform
from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .const import (
    DOMAIN,
    API_BASE_PATH,
    DEFAULT_SCAN_INTERVAL,
    SERVICE_SET_IMAGE,
    ATTR_DEVICE_ID,
    ATTR_IMAGE_NAME,
)

_LOGGER = logging.getLogger(__name__)

PLATFORMS = [Platform.SENSOR, Platform.SELECT, Platform.IMAGE]


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Set up Kokonna from a config entry."""
    _LOGGER.error("=== async_setup_entry called for entry %s ===", entry.entry_id)
    coordinator = KokonnaDataUpdateCoordinator(hass, entry)
    await coordinator.async_config_entry_first_refresh()

    hass.data.setdefault(DOMAIN, {})[entry.entry_id] = coordinator

    # 兼容新旧版本 HA
    if hasattr(hass.config_entries, "async_forward_entry_setups"):
        _LOGGER.error("Using async_forward_entry_setups for platforms: %s", PLATFORMS)
        await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    else:
        _LOGGER.error("Using legacy async_forward_entry_setup")
        for platform in PLATFORMS:
            hass.async_create_task(
                hass.config_entries.async_forward_entry_setup(entry, platform)
            )

    # 注册服务
    async def handle_set_image(call):
        device_id = call.data.get(ATTR_DEVICE_ID)
        image_name = call.data.get(ATTR_IMAGE_NAME)
        if device_id is None or image_name is None:
            _LOGGER.error("Missing device_id or image_name")
            return
        for entry_id, coord in hass.data[DOMAIN].items():
            if coord.device_id == device_id:
                await coord.async_set_image(image_name)
                return
        _LOGGER.error("Device %s not found", device_id)

    hass.services.async_register(DOMAIN, SERVICE_SET_IMAGE, handle_set_image)
    _LOGGER.error("=== async_setup_entry completed successfully ===")
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Unload a config entry."""
    if hasattr(hass.config_entries, "async_unload_platforms"):
        unload_ok = await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
    else:
        unload_ok = all(
            await asyncio.gather(
                *[
                    hass.config_entries.async_forward_entry_unload(entry, platform)
                    for platform in PLATFORMS
                ]
            )
        )
    if unload_ok:
        hass.data[DOMAIN].pop(entry.entry_id)
        if not hass.data[DOMAIN]:
            hass.services.async_remove(DOMAIN, SERVICE_SET_IMAGE)
    return unload_ok


class KokonnaDataUpdateCoordinator(DataUpdateCoordinator):
    """Class to manage fetching Kokonna data."""

    def __init__(self, hass: HomeAssistant, entry: ConfigEntry) -> None:
        """Initialize coordinator."""
        self.hass = hass
        self.entry = entry
        self.host = entry.data["host"].rstrip("/")
        self.base_url = f"{self.host}{API_BASE_PATH}"
        self.token = entry.data["token"]
        self.device_name = entry.data["name"]
        self.device_info = entry.data.get("device_info", {})
        self.device_id = self.device_info.get("serial", entry.entry_id)

        self.session = async_get_clientsession(hass)

        super().__init__(
            hass,
            _LOGGER,
            name=DOMAIN,
            update_interval=timedelta(seconds=DEFAULT_SCAN_INTERVAL),
        )
        _LOGGER.error("Coordinator initialized for device %s", self.device_name)

    async def _async_update_data(self) -> dict:
        """Fetch data from API."""
        try:
            device_data = await self._fetch_device()
            images_data = await self._fetch_images()
            return {
                "device": device_data,
                "images": images_data.get("list", []),
            }
        except Exception as err:
            raise UpdateFailed(f"Error communicating with API: {err}") from err

    async def _fetch_device(self) -> dict:
        async with self.session.get(f"{self.base_url}/info", headers=self.headers, timeout=6) as resp:
            if resp.status != 200:
                raise UpdateFailed(f"Device API error: {resp.status}")
            return await resp.json()

    async def _fetch_images(self) -> dict:
        async with self.session.get(f"{self.base_url}/images", headers=self.headers, timeout=6) as resp:
            if resp.status != 200:
                raise UpdateFailed(f"ListImages API error: {resp.status}")
            data = await resp.json()
            return {"list": [{"name": name, "current": name == data.get("current")} for name in data.get("images", [])], **data}

    @property
    def headers(self):
        return {"Authorization": f"Bearer {self.token}"}

    async def async_set_image(self, image_name: str) -> bool:
        if not any(i.get("name") == image_name for i in (self.data or {}).get("images", [])):
            return False
        try:
            async with self.session.post(f"{self.base_url}/show", headers=self.headers, data={"name": image_name}, timeout=8) as resp:
                if resp.status == 200:
                    await self.async_refresh()
                    return True
                return False
        except Exception:
            return False

    async def async_get_image(self, name: str) -> bytes:
        async with self.session.get(f"{self.base_url}/image", params={"name": name}, headers=self.headers, timeout=8) as resp:
            resp.raise_for_status()
            return await resp.read()

