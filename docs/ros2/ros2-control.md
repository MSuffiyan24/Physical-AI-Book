---
sidebar_position: 6
title: ROS 2 Control
---

# ROS 2 Control

ROS 2 Control is a framework for real-time control of robots in ROS 2. It abstracts the hardware access and provides standard interfaces for controllers.

## Architecture

```mermaid
graph TD
    A[Controller Manager] -->|Updates| B[Controllers]
    B -->|Command| C[Hardware Interface]
    C -->|State| B
    C -->|Read/Write| D[Real Robot / Sim]
```

### Components

1.  **Controller Manager**: Manages the lifecycle of controllers (load, start, stop, configure). It connects the controllers to the hardware abstraction.
2.  **Hardware Interface**: A C++ plugin that communicates with the physical hardware (or simulation like Gazebo/Isaac Sim). It exposes:
    - **State Interfaces**: Read sensors (position, velocity, effort).
    - **Command Interfaces**: Write commands (position, velocity, effort).
3.  **Controllers**: Implement control logic (e.g., `JointTrajectoryController`, `DiffDriveController`). They read state and write commands.

## Typical Flow

1.  User sends a `JointTrajectory` goal to the controller.
2.  The `JointTrajectoryController` computes the required commands for the current timestamp.
3.  The commands are sent to the `HardwareInterface`.
4.  The `HardwareInterface` sends signals to the motor drivers.
