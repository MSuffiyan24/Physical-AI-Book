---
sidebar_position: 1
title: Gazebo Simulation
---

# Gazebo Simulation

Simulation is a critical step in the Physical AI development cycle. It allows you to test your algorithms, verify your robot's kinematic model, and train AI models in a safe, repeatable, and cost-effective environment before deploying to physical hardware.

## Why Gazebo?

Gazebo (specifically the newer **Gazebo Harmonic**) is the standard simulator for ROS 2. It provides:
- A robust physics engine (DART, Bullet, etc.)
- Rich sensor simulation (Lidar, Cameras, IMU)
- Seamless ROS 2 integration via the `ros_gz` bridge
- A distributed architecture for high performance

## Installation (Harmonic)

Gazebo Harmonic is the recommended version for ROS 2 Jazzy.

```bash
sudo apt-get update
sudo apt-get install ros-${ROS_DISTRO}-ros-gz
```

Verify your installation:
```bash
gz sim --version
```

## SDF vs URDF

- **URDF (Unified Robot Description Format)**: The standard ROS 2 format for describing robot kinematics and dynamics. It is primarily used for visualization (RViz) and state estimation.
- **SDF (Simulation Description Format)**: The native Gazebo format. It is more flexible and can describe entire worlds, lighting, and complex physics properties that URDF cannot.

**Note**: In modern ROS 2 workflows, Gazebo can automatically convert your URDF to SDF at runtime when spawning the robot.

## Running the Simulation

You can launch a basic Gazebo world using:

```bash
ros2 launch ros_gz_sim gz_sim.launch.py gz_args:="empty.sdf"
```

### Spawning a Robot

To spawn your robot (from a URDF file) into the simulation:

```bash
ros2 run ros_gz_sim create -file /path/to/your_robot.urdf -name my_robot
```

## Bridging Topics

Gazebo and ROS 2 use different communication protocols. To "see" simulation data in ROS 2 (and vice versa), you must bridge the topics.

Example: Bridge the velocity command topic (`/cmd_vel`) and the odometry topic (`/odom`):

```bash
ros2 run ros_gz_bridge parameter_bridge /cmd_vel@geometry_msgs/msg/Twist@gz.msgs.Twist /odom@nav_msgs/msg/Odometry@gz.msgs.Odometry
```

The `@` symbol defines the mapping: `[ROS2 Topic]@[ROS2 Msg Type]@[GZ Msg Type]`.