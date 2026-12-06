# 🌱 Smart Drip Irrigation With Live Dashboard

A Raspberry Pi Pico based smart drip irrigation system that monitors temperature and humidity using a DHT11 sensor, controls water flow using a relay and solenoid valve, and shows live data on a web dashboard.

## 📌 Project Overview

Manual watering wastes water and needs constant attention, especially for small farms and gardens.

This project implements an automatic drip irrigation mechanism. The Raspberry Pi Pico reads sensor data, controls the solenoid valve through a transistor-driven relay circuit, and serves a live dashboard that can be opened from any device on the same network.

This project demonstrates practical implementation of embedded systems, sensor interfacing, relay driving, Raspberry Pi Pico programming, and web dashboard development.

## 🎯 Objectives

- Monitor temperature and humidity using the DHT11 sensor.
- Process sensor input using Raspberry Pi Pico.
- Control the solenoid valve automatically through a relay.
- Drive the relay safely using a BC547 transistor.
- Display live sensor data on a web dashboard.
- Develop a low-cost, practical irrigation solution.

## 🛠️ Hardware Components

- Raspberry Pi Pico
- DHT11 Temperature & Humidity Sensor
- BC547 Transistor
- Relay Module
- Solenoid Valve
- Power Supply
- Sprayer / Drip Plumbing Parts
- Connecting Wires
- PCB / Perfboard

*Component models and specifications may vary depending on the hardware used.*

## 💻 Technologies Used

- Raspberry Pi Pico
- MicroPython
- Sensor Interfacing
- Relay & Transistor Driver Circuit
- HTML / CSS / JavaScript Dashboard
- Wi-Fi Communication

## ⚙️ Working Principle

1. The DHT11 sensor continuously measures temperature and humidity.
2. The Raspberry Pi Pico reads the sensor values.
3. Based on the programmed condition, the Pico triggers the relay through the BC547 transistor.
4. The relay switches the solenoid valve ON or OFF to control water flow.
5. The Pico serves a web dashboard showing live readings and valve status.

## 🔄 System Flow

DHT11 Sensor ↓ Raspberry Pi Pico ↓ BC547 Transistor ↓ Relay Module ↓ Solenoid Valve ↓ Drip Irrigation ↓ Live Dashboard

## 📷 Project Images
<p align="center">
  <img src="Smart-Drip-Irrigation-With-Live-Dashboard/Project_Photos/IMG_01.jpeg" width="300" height="400"></td>
  <img src="Smart-Drip-Irrigation-With-Live-Dashboard/Project_Photos/IMG_02.jpeg" width="300" height="400"></td>
</p>
<p align="center">
  <img src="Smart-Drip-Irrigation-With-Live-Dashboard/Project_Photos/IMG_03.jpeg" width="300" height="400"></td>
  <img src="Smart-Drip-Irrigation-With-Live-Dashboard/Project_Photos/IMG_04.jpeg" width="300" height="400"></td>
</p>
<p align="center">
  <img src="Smart-Drip-Irrigation-With-Live-Dashboard/Project_Photos/IMG_05.jpeg" width="400" height="200"></td>
  <img src="Smart-Drip-Irrigation-With-Live-Dashboard/Project_Photos/IMG_06.jpeg" width="400" height="200"></td>
</p>
<p align="center">
  <img src="Smart-Drip-Irrigation-With-Live-Dashboard/Project_Photos/IMG_07.jpeg" width="350" height="400"></td>
  <img src="Smart-Drip-Irrigation-With-Live-Dashboard/Project_Photos/IMG_08.jpeg" width="350" height="400"></td>
</p>
<p align="center">
  <img src="Smart-Drip-Irrigation-With-Live-Dashboard/Project_Photos/IMG_09.jpeg" width="350" height="400"></td>
  <img src="Smart-Drip-Irrigation-With-Live-Dashboard/Project_Photos/IMG_10.jpeg" width="350" height="400"></td>
</p>

## 📂 Project Structure

```
Smart-Drip-Irrigation-With-Live-Dashboard/
│
├── README.md
│
└── Smart-Drip-Irrigation-With-Live-Dashboard/
    ├── Smart_Drip_Irrigation_With_Live_Dashboard.py
    ├── Smart_Drip_Irrigation_With_Live_Dashboard_Final.pdf
    ├── Project_Datasheets/
    ├── Project_Photos/
    ├── 01_DHT11_Sensor.pdf
    ├── 02_BC547_Relay_Driver.pdf
    ├── 03_Power_Supply_and_Solenoid_Valve.pdf
    ├── 04_System_Overview_Build_and_Testing.pdf
    ├── 05_Raspberry_Pi_Pico_MicroPython_Guide.pdf
    ├── 06_Soldering_Guide.pdf
    ├── 07_Sprayer_Plumbing_Guide.pdf
    ├── 08_HTML_Coding_Data.pdf
    └── 09_Realy_Ckt.pdf
```

## 📄 Project Report

The complete project report is available here:

[Smart_Drip_Irrigation_With_Live_Dashboard_Final_Report.pdf](Smart-Drip-Irrigation-With-Live-Dashboard/Smart_Drip_Irrigation_With_Live_Dashboard_Final_Report.pdf)

## 📚 Step by Step Guides

| No. | Guide |
|-----|-------|
| 01 | DHT11 Sensor |
| 02 | BC547 Relay Driver |
| 03 | Power Supply and Solenoid Valve |
| 04 | System Overview, Build and Testing |
| 05 | Raspberry Pi Pico MicroPython Guide |
| 06 | Soldering Guide |
| 07 | Sprayer Plumbing Guide |
| 08 | HTML Coding Data |
| 09 | Relay Circuit |

## 👥 Team Members

- Sanjay N. Mali
- Poonam D. Shinde
- Rashmi S. Chaudhari
- Ashlesha S. Chand
- Samiksha P. Patil

## 🎓 Project Guide
- Prof. Dr. P. S. Patil

Developed under the guidance of the project guide at SSVPS's Bapusaheb Shivajirao Deore College of Engineering, Dhule.

## 🚀 Future Scope

The system can be further improved by:

- Adding more sensors such as rain and soil temperature for smarter watering.
- Adding a mobile application for remote control.
- Integrating cloud-based monitoring and data logging.
- Adding weather-based irrigation scheduling.
- Adding multiple valves for zone-wise irrigation.
- Adding solar power support.

## 📚 Learning Outcomes

Through this project, we gained practical experience in:

- Raspberry Pi Pico programming
- Sensor interfacing
- Relay and transistor driver circuits
- Web dashboard development
- Soldering and hardware integration
- Plumbing and drip irrigation setup
- Embedded project development

## 🔐 Security Note

Do not publish Wi-Fi names, passwords, API keys, or other sensitive information in this public repository.

Wi-Fi credentials used in the code should be configured locally before uploading to the Pico.
