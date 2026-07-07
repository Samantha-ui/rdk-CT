# Complete Competition Scheme of Chest CT Intelligent Auxiliary Diagnosis System Based on RDK X5 for Digu Robot Contest

[简体中文 Version](./README_cn.md)

## Project Directory Structure
1. wwtx/wwt: PC upper computer visualization interface (PyQt interactive panel, CT image visualization display)
2. web-src/ican: The second PyQt front-end project, an interactive interface dedicated to intelligent chest CT diagnosis
3. openmv-version: Independent OpenMV machine vision recognition program, including camera image acquisition, color target detection, and UART serial communication for coordinate transmission
4. esp32_firmware: Servo gimbal control program for ESP32 lower computer, which automatically tracks targets after receiving visual coordinate data

## Hardware List
- OpenMV Vision Development Board
- ESP32 Microcontroller
- Dual-axis Servo Gimbal
- RDK X5 Development Board
- Display Screen

## Operating Environment
### 1. PC Upper Computer (wwtx/wwt)
Python 3.8, GUI Framework: PyQt
One-click dependency installation:
```bash
pip install -r requirements.txt
```
Launch command:
```bash
python main.py
```

### 2. Secondary PC Interactive Terminal (web-src/ican)
Also developed with Python 3.8 + PyQt. It serves as the visualization panel for LungAI intelligent chest CT diagnosis, sharing identical dependent libraries and the `requirements.txt` file with the wwtx project.
Startup method: Navigate to the web-src/ican directory and run the corresponding main Python file to launch the CT diagnosis interface.

### 3. OpenMV Vision Module (openmv-version)
Built-in sensor, image and pyb serial libraries are used to implement image capture and coordinate data transmission.

### 4. ESP32 Lower Computer (esp32_firmware)
Compiled via Arduino IDE, dependent libraries: HardwareSerial, ESP32Servo
Unified serial port parameter: 115200 8N1

## Communication Logic
OpenMV transmits target offset coordinates to UART0 of ESP32 through UART3, and ESP32 automatically adjusts the servo gimbal to track targets.