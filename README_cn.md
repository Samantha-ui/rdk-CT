# 地瓜机器人大赛 基于RDK X5的胸部CT智能辅助诊断系统完整参赛方案

[English Version](./README.md)

## 项目分层结构
1. wwtx/wwt：PC上位可视化界面（PyQt交互面板、CT图像可视化展示）
2. 网页源码/ican：第二套PyQt前端页面工程（胸部CT智能诊断交互界面）
3. openmv-version：独立OpenMV机器视觉识别代码（摄像头采集、目标颜色检测、UART串口通信下发坐标）
4. esp32_firmware：ESP32下位机舵机云台控制程序，接收视觉坐标自动追踪目标

## 硬件清单
1. OpenMV视觉开发板
2. ESP32单片机
3. 双轴舵机云台
4. RDK X5开发板
5. 显示屏

## 运行环境
### 1. PC上位端（wwtx/wwt）
Python 3.8，GUI框架PyQt
一键安装依赖：`pip install -r requirements.txt`
启动命令：`python main.py`

### 2. 第二套PC交互端（网页源码/ican）
同样基于Python3.8 + PyQt开发，LungAI胸部CT智能诊断可视化界面，依赖库与wwtx工程完全一致，可共用requirements.txt环境清单
启动方式：进入网页源码/ican目录，执行对应主py文件运行CT诊断界面

### 3. OpenMV视觉端（openmv-version）
内置sensor、image、pyb串口库，实现图像采集与坐标下发

### 4. ESP32下位机（esp32_firmware）
Arduino IDE编译，依赖HardwareSerial、ESP32Servo库
串口统一波特率：115200 8N1

## 通信逻辑
OpenMV通过UART3将目标偏移坐标下发至ESP32 UART0，ESP32自动调整云台舵机追踪目标