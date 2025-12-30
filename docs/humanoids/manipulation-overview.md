# Manipulation Fundamentals

Humanoid manipulation is the art of using robotic arms and hands to interact with the physical world. This module covers the core components required for a humanoid to reach, grasp, and move objects safely.

## Prerequisites

Before starting this module, you should have a solid understanding of:
- **Humanoid Kinematics**: Forward and Inverse Kinematics principles.
- **ROS 2 Controllers**: Experience with `ros2_control` or standard rclpy nodes.
- **Pinocchio**: Familiarity with rigid body dynamics libraries.

## Core Concepts

### 1. Degrees of Freedom (DoF)
Humanoid arms typically have **7 DoF** (shoulder, elbow, wrist), providing the redundancy needed to reach targets while avoiding collisions. This redundancy allows the robot to reach a specific point in space while simultaneously adjusting its elbow position to avoid an obstacle.

### 2. Inverse Kinematics (IK)
IK is the mathematical process of calculating joint angles from a desired Cartesian position and orientation. We use the **Pinocchio** library for efficient IK solving.

```python
# Quick IK Solving with Pinocchio
import pinocchio as pin
import numpy as np

# Load model
model = pin.buildModelFromUrdf("h1.urdf")
data = model.createData()

# Define target
target_pose = pin.SE3(np.eye(3), np.array([0.5, 0.2, 0.8]))
joint_id = model.getFrameId("hand_link")

# Solve
q = pin.neutral(model)
success = solve_ik_numerically(model, data, joint_id, target_pose, q)
```

### 3. Grasping Strategies
Grasping involves coordinating multiple fingers to secure an object. We focus on:
- **Power Grasps**: Using the whole hand for stability (e.g., holding a tool).
- **Pinch Grasps**: Using fingertips for precision (e.g., picking up a small screw).

### 4. Force & Impedance Control
To interact safely with surfaces, robots must be compliant. Impedance control allows us to adjust how "stiff" or "soft" the robot's touch is, preventing damage to the environment or the robot itself.

## Module Scope
- **Simulator**: [NVIDIA Isaac Sim](../isaac/isaac-sim-setup.md)
- **Robot Model**: Unitree H1
- **Control Framework**: ROS 2 Humble
- **Manipulation Tasks**: Integrated Pick and Place
