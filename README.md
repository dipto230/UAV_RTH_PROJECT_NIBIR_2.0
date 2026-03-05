# Autonomous UAV Return-To-Home Simulation

## Overview

This project simulates an **Autonomous UAV Return-To-Home (RTH) decision system** based on remaining battery energy.
The system continuously monitors the UAV’s position and available energy. When the energy becomes insufficient to safely return to the home location, the system triggers an **RTH decision or emergency landing**.

A **Python-based telemetry dashboard** visualizes the UAV flight path, battery level, distance from home, and emergency conditions in real time.

---

## Features

* Real-time UAV position simulation
* Energy consumption monitoring
* Autonomous Return-To-Home (RTH) decision logic
* Emergency landing trigger
* Python telemetry visualization dashboard
* Flight path tracking
* Distance calculation from home position
* Live UAV monitoring graph

---

## Project Structure

```
UAV_RTH_Project
│
├── main.cpp
├── UAV.cpp
├── UAV.h
├── RTHDecision.cpp
├── RTHDecision.h
│
├── simulation
│   └── uav_data.txt
│
├── visualization
│   └── uav_visualizer.py
│
├── uav_sim.exe
│
└── README.md
```

---

## System Workflow

1. The **C++ simulation** generates UAV telemetry data:

   * X position
   * Y position
   * Remaining energy

2. The data is written into:

```
simulation/uav_data.txt
```

3. The **Python visualization script** reads this file continuously.

4. A **live dashboard graph** displays:

   * UAV flight path
   * Home location
   * Battery level
   * Distance from home
   * Emergency landing trigger

---

## Technologies Used

* **C++** – UAV simulation and RTH decision logic
* **Python** – Telemetry visualization
* **Matplotlib** – Real-time flight path graph
* **File-based telemetry communication**

---

## Return-To-Home Logic

The RTH decision is triggered based on **remaining usable energy**.

Example logic:

```
if (energy < required_energy_to_return)
    trigger RTH
```

If the UAV does not have enough energy to reach home safely, an **Emergency Landing** is initiated.

---

## Installation

### 1. Clone the repository

```
git clone https://github.com/yourusername/UAV_RTH_Project.git
cd UAV_RTH_Project
```

---

### 2. Install Python dependencies

```
pip install matplotlib
```

---

## Running the Simulation

### Step 1: Run UAV simulation

```
.\uav_sim.exe
```

This generates UAV telemetry data.

---

### Step 2: Start the visualization dashboard

```
python visualization/uav_visualizer.py
```

---

## Visualization Dashboard

The telemetry dashboard displays:

* UAV current position
* Flight path
* Home location
* Battery percentage
* Distance from home
* Return-to-home path
* Emergency landing warning

---

## Example Output

Console Output:

```
UAV Position: 123,123
Usable Energy: 72.5
RTH TRIGGERED
Emergency Landing!
```

Dashboard:

* Live UAV movement
* Flight trajectory
* Return path visualization

---

## Future Improvements

* 3D UAV trajectory visualization
* Real UAV telemetry protocol support (MAVLink)
* Battery consumption modeling
* Obstacle avoidance simulation
* GUI control panel

---

## Author

Developed as part of an **Autonomous UAV Decision System simulation project**.

---

## License

This project is for **educational and research purposes**.
