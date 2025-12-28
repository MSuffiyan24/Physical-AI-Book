# Data Model & Interfaces: Simulation Module

**Feature**: 007-simulation-module-content
**Date**: 2025-12-28

## Documentation Entities

These entities represent the new Markdown files to be added to `docs/simulation/`.

| Filename | Title | Key Sections | Status |
|----------|-------|--------------|--------|
| `gazebo.md` | Gazebo Simulation | Installation (Harmonic), SDF vs URDF, World creation | New |
| `unity-setup.md` | Unity Setup | Unity Hub, Editor Install (2022.3), Robotics Hub Package | New |
| `unity-bridge.md` | ROS-Unity Bridge | TCP Endpoint, Connector Config, WSL2 Networking | New |
| `sensors-sim.md` | Sensor Simulation | Lidar/Camera in Gazebo vs Unity | New |
| `troubleshooting.md` | Troubleshooting | Bridge connection issues, GPU drivers, WSL2 | New |

## User Artifacts (Interfaces)

These are the files/configs the user will learn to create or manipulate.

### 1. Gazebo Launch File
- **File**: `launch/sim.launch.py`
- **Responsibilities**:
    - Start `ros_gz_sim`.
    - Spawn URDF using `ros_gz_sim create`.
    - Start `ros_gz_bridge`.

### 2. Unity Project Structure
- **Assets/Robotics/URDF**: Folder containing imported robot assets.
- **GameObjects**:
    - `ROSConnection`: Global manager for the TCP link.
    - `Robot`: The articulation body GameObject.

### 3. ROS-TCP-Endpoint Config
- **File**: `config/params.yaml`
- **Parameters**:
    - `ROS_IP`: The IP address to bind to (typically `0.0.0.0` for WSL2).
    - `ROS_TCP_PORT`: Default `10000`.