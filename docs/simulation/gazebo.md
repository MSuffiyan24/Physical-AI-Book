---
sidebar_position: 1
title: Gazebo Simulation
---

# Gazebo Simulation

Gazebo is the standard simulator for ROS 2. In this book, we primarily target **Gazebo Harmonic**, which is the recommended version for ROS 2 Jazzy.

## Installation (Harmonic)

To install Gazebo Harmonic along with the ROS 2 integration packages, run the following commands:

```bash
sudo apt-get update
sudo apt-get install ros-${ROS_DISTRO}-ros-gz
```

Verify the installation by checking the version:
```bash
gz sim --version
```

## SDF vs URDF

- **URDF (Unified Robot Description Format)**: The standard ROS 2 format for describing robot kinematics and dynamics. It is primarily used by `robot_state_publisher` and RViz.
- **SDF (Simulation Description Format)**: The native Gazebo format. It is more flexible than URDF, supporting complex environments (worlds), lighting, and physics properties.

While you will mostly work with URDF for your robot models, Gazebo converts them to SDF internally when spawning.

## Running the Simulation

You can launch an empty Gazebo world using the provided ROS 2 launch files:

```bash
ros2 launch ros_gz_sim gz_sim.launch.py gz_args:="empty.sdf"
```

### Spawning a Robot

To spawn a robot from a URDF file in your workspace:

```bash
ros2 run ros_gz_sim create -file /path/to/your_robot.urdf -name my_robot
```

### Bridging Topics

Gazebo and ROS 2 use different communication protocols. You need a bridge to send messages between them (e.g., `/cmd_vel` for movement).

```bash
ros2 run ros_gz_bridge parameter_bridge /cmd_vel@geometry_msgs/msg/Twist@gz.msgs.Twist
```
