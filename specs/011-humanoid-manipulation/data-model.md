# Data Model & Interfaces: Humanoid Manipulation

**Feature**: 011-humanoid-manipulation
**Date**: 2025-12-28

## Documentation Entities

| Filename | Title | Key Sections | Status |
|----------|-------|--------------|--------|
| `manipulation-overview.md` | Manipulation Fundamentals | Degrees of Freedom, Workspace, Control Paradigms | New |
| `ik-arm-control.md` | Arm Control & IK | Pinocchio setup, Cartesian targets, Trajectory execution | New |
| `grasping-hand-control.md` | Hand & Grasping | 3-finger control, Power vs Pinch grasps, Contact sensors | New |
| `force-impedance-control.md` | Force Control | Stiffness/Damping tuning, Contact stability, Surface following | New |
| `simulation-integration.md` | Full Sim Tutorial | Isaac Sim Scene, Pick and Place pipeline | New |

## ROS 2 Topic Interface

| Topic | Type | Description |
|-------|------|-------------|
| `/arm/target_pose` | `geometry_msgs/PoseStamped` | Desired Cartesian pose for the end-effector. |
| `/hand/grasp_command` | `std_msgs/Int8` | Grasp state (0=Open, 1=Close, 2=Pinch). |
| `/arm/stiffness` | `std_msgs/Float64` | Adjustable stiffness for impedance control. |
| `/arm/force_feedback` | `geometry_msgs/WrenchStamped` | Measured force/torque at the wrist. |
| `/joint_states` | `sensor_msgs/JointState` | Current robot configuration. |

## Key Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `robot_model` | `string` | `unitree_h1` | URDF identifier. |
| `ik_solver` | `string` | `pinocchio` | Solver backend. |
| `control_mode` | `string` | `impedance` | Active control strategy. |
