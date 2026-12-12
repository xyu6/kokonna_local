# Kokonna Digital Frame for Home Assistant

语言 / Language: [简体中文](#简体中文) | [English](#english)

---

## 简体中文

![Version](https://img.shields.io/badge/version-v0.0.1-blue)

这是一个为 **KoKonna Digital Frame** 提供局域网控制的 Home Assistant 自定义集成。它通过相框的 Local API 读取状态和相册，并在局域网内切换相框显示的图片，不调用云端 API。

### 🚀 快捷添加 (Quick Setup)

如果你已经安装了 HACS，可以直接点击下方的官方蓝色按钮，一键将本仓库添加到你的 HACS 自定义存储库中并开始下载：

[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=patrickchen914&repository=kokonna&category=integration)

---

### ✨ 主要功能

* 🖼️ **本地图片控制**：浏览相框本地相册，并通过文件名选择要显示的图片。
* ⚙️ **局域网状态监控**：读取电量、固件、屏幕尺寸和显示状态等信息。
* 🎨 **完美本地化**：完美适配 Home Assistant 的本地品牌图标（Brand Icons）与暗色模式，支持多语言本地化。

### 📦 安装方法

目前本集成支持**手动安装**与 **HACS 添加**：

1. 下载本仓库的最新代码压缩包并解压。
2. 将 `custom_components/kokonna` 文件夹完整复制到你 Home Assistant 配置目录下的 `custom_components/` 文件夹中。
3. **重启** Home Assistant。

### ⚙️ 局域网配置

添加集成时输入相框的局域网地址（例如 `http://192.168.1.50`）和 Local API 令牌。相框需处于 Local API 唤醒窗口内。

#### 🔑 获取本地令牌
在相框本地浏览器界面打开 **Settings → Local API**，开启 Local API 后复制显示的本地令牌和局域网地址。令牌与云端 API key 不同。

#### 🗺️ 配置步骤：
1. 重启 HA 后，前往 HA 的 **设置 -> 设备与服务 -> 添加集成**。
2. 搜索并选择 **Kokonna Digital Frame**。
3. 输入相框局域网地址和 Local API 令牌并提交。

### 🛠️ 支持的实体类型

成功添加设备后，集成将自动生成以下实体：
* `image.kokonna_digital_frame` - 用于显示、刷新和推送当前相框图像。
* `sensor.*` - 监控相框的在线状态、系统状态、SD卡容量等信息。
* `select.*` - 提供播放策略、配置项切换的选择菜单。

---

## English

![Version](https://img.shields.io/badge/version-v0.0.1-blue)

This is a custom Home Assistant integration tailored for the **Kokonna Digital Frame**. It allows you to seamlessly integrate, automate, and monitor your digital frame directly within Home Assistant.

### 🚀 Quick Setup

If you have HACS installed, you can click the official blue button below to instantly add this repository as a custom repository and start downloading:

[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=patrickchen914&repository=kokonna&category=integration)

---

### ✨ Features

* 🖼️ **Image Control & Push**: Fully supports the `image` platform to display, refresh, and push new graphics to your frame dynamically.
* ⚙️ **State Monitoring**: Automatically exposes `sensor` and `select` entities to track device metrics (e.g., resolution, SD card capacity, firmware version) and switch playback modes.
* 🎨 **Native Brand Assets**: Fully optimized with native brand icons, light/dark mode support, and multi-language translations.

### 📦 Installation

This integration can be installed **manually** or via **HACS**:

1. Download the latest release of this repository.
2. Copy the `custom_components/kokonna` directory into your Home Assistant's `custom_components/` directory.
3. **Restart** Home Assistant.

### ⚙️ Configuration & API Key Location

This integration supports standard **Config Flow (UI Configuration)**. You will need the device's **API Key** during setup.

#### 🔑 How to get the API Key:
1. Open the companion mobile app for your digital frame and navigate to **"Frame Settings" (画框设置)**.
2. Scroll to the bottom of the page to find the **API Key**, then click the copy icon.
3. Paste it into the Home Assistant configuration prompt.

![API Key Location](API%20Key%20Demo.jpg)

#### 🗺️ Setup Steps:
1. After restarting HA, go to **Settings -> Devices & Services -> Add Integration**.
2. Search for **Kokonna Digital Frame**.
3. Enter your device's IP address and API Key as prompted to complete the setup.

### 🛠️ Supported Entities

Once configured, the integration will expose the following entities:
* `image.kokonna_digital_frame` - For displaying, updating, and pushing images to the frame.
* `sensor.*` - For tracking connectivity, hardware capacity, or state metrics.
* `select.*` - For managing playback profiles and options.

---

## 📄 License & Contribution

If you encounter any bugs or have feature requests, feel free to open an **Issue** or submit a **Pull Request**!
