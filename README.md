# Industrial Machine Fault Detection System

This project simulates a **fault detection system for industrial machines**, such as pumps or motors. It reads sensor data, detects abnormal conditions, and visualizes the machine status in a **real-time interactive dashboard**.  

The system is divided into two main components:  

1. **`fault_detection.py`** – Core logic for simulating sensors and analyzing readings.  
2. **`dashboard.py`** – Interactive dashboard built with Dash to visualize machine status.

---

## Project Overview

Industrial machines are equipped with sensors to monitor important parameters, such as:

- **Temperature** – Machine overheating or cooling failure  
- **Pressure** – Low or high pressure caused by leaks or blockages  
- **Vibration** – Mechanical issues such as worn bearings or imbalance  
- **Flow Rate** – Pump or fluid flow issues  
- **Current** – Electrical overload in motors  

The system simulates these sensor readings and evaluates them against **safe and warning limits**. If a sensor goes beyond safe limits, it triggers a **fault alert**. If it approaches the edge of safe limits, it triggers a **warning**.  

---

## Features

- Simulates sensor readings for different scenarios: normal operation, overheating, bearing issues, low pressure, motor overload, or random faults.  
- Checks each sensor value against **safe and warning limits**.  
- Generates **fault and warning messages** with recommended actions.  
- Provides **overall machine status**: OK, Warning, or Fault.  
- Interactive **real-time dashboard** using Plotly Dash:  
  - Displays latest sensor readings  
  - Shows machine status with clear icons  
  - Automatically updates every second to simulate live monitoring  

---

## Sensor Ranges

Each sensor has **safe limits** and **warning limits** to determine its status.

| Sensor          | Safe Range       | Warning Range     |
|-----------------|----------------|-----------------|
| Temperature (°C) | 20 – 80         | 25 – 70         |
| Pressure (bar)  | 2 – 8           | 2.5 – 7.5       |
| Vibration (mm/s)| 0 – 7.5         | 0 – 6           |
| Flow Rate (L/min)| 30 – 120       | 40 – 110        |
| Current (A)     | 5 – 20          | 6 – 18          |

- **FAULT**: Sensor goes beyond safe range  
- **WARNING**: Sensor approaches safe range edges  
- **OK**: Sensor within safe range  

Overall machine status is determined as:

- `FAULT` if any sensor has a fault  
- `WARNING` if no fault but at least one warning  
- `OK` if all sensors are normal

---

## Dashboard Features

- Built using **Dash**, a Python framework for web-based dashboards.  
- Displays real-time **sensor readings** in a table format.  
- Shows **overall machine status** with colored icons: ✅ for OK, ⚠️ for Warning, 🔴 for Fault.  
- Updates automatically every second to simulate a **live monitoring system**.

---

## Live Monitoring

The system can simulate a continuous monitoring loop:

- Each second, sensors are read and analyzed.  
- Any **fault or warning** is immediately flagged and displayed.  
- Historical readings can be recorded for trend analysis.  

---

## Visualization

The dashboard provides clear visual feedback:

| Component          | Description |
|-------------------|-------------|
| Sensor Table       | Displays all sensors with current readings and units |
| Machine Status     | Shows overall machine condition using icons |
| Fault / Warning    | Highlights active faults or warnings with detailed messages |

---

## Dependencies

This project requires Python 3.9+ and the following packages:
