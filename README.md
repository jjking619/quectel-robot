# TonyPi on Quectel Pi M2

这是 M2 开发板上当前运行的 TonyPi 移植版本，控制手机 App 为 WonderPi。源码目录固定为 `/home/pi/TonyPi`，服务以 `pi` 用户运行。

## 已验证环境

- Quectel Pi M2，Debian 13 aarch64
- Python 3.12 虚拟环境：`/home/pi/TonyPi/.venv`
- 舵机扩展板：40Pin 连接，串口 `/dev/ttyS1`
- USB 摄像头：`/dev/v4l/by-id/usb-icSpring_icspring_camera-video-index0`
- 热点 `HW-9EDA6057`，地址 `192.168.149.1/24`
- WonderPi 发现服务 UDP 9027/9025、控制接口 TCP 9030、MJPEG TCP 8080

## 部署

1. 在 M2 上准备 `pi` 用户和 Python 3.12，然后将 `TonyPi/` 复制到 `/home/pi/TonyPi`，设置目录归属 `pi:pi`。
2. 创建虚拟环境并安装依赖：

   ```sh
   python3.12 -m venv /home/pi/TonyPi/.venv
   /home/pi/TonyPi/.venv/bin/python -m pip install -r /home/pi/TonyPi/requirements.m2.txt
   ```

3. 确认 `/dev/ttyS1`、USB 摄像头设备存在。若设备路径不同，可在服务环境中设置 `TONYPI_SERIAL_DEVICE`、`TONYPI_CAMERA_DEVICE`；摄像头配置使用 `TonyPi/camera_setting.yaml`。
4. 以 root 运行 `AP_PASSWORD=你的热点密码 sh deploy/setup-hotspot.sh`。脚本使用 NetworkManager 配置与当前 M2 相同的热点参数；原 Pi 若同时开机，应关闭其同名热点。
5. 将 `deploy/*.service` 放入 `/etc/systemd/system/`，运行 `systemctl daemon-reload && systemctl enable --now tonypi.service tonypi-discovery.service`。
6. 用 `systemctl status tonypi.service tonypi-discovery.service` 和 `ss -lntup | grep -E ':(8080|9030|9027)'` 检查服务。手机连接热点，在 WonderPi 中选择 TonyPi 直连模式。

## 仓库范围

保存了当前开机服务需要的源码、动作组、摄像头与标定配置。未收录虚拟环境、运行缓存、历史备份、教程示例、独立语音课程音频、独立传感器课程权重及未被当前服务加载的模型文件。依赖版本记录在 `requirements.m2.txt`。

`MjpgServer.py` 为用户要求恢复后的原始无限帧率版本。若 Wi-Fi 信号偏弱，视频和控制可能同时延迟；仓库未包含之前试验的限帧改动。
