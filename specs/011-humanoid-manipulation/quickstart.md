# Quickstart: Humanoid Manipulation

**Feature**: 011-humanoid-manipulation

## Environment Setup

1. **Install Dependencies**:
   ```bash
   pip install pinocchio
   sudo apt install ros-humble-moveit-common
   ```

2. **Launch Simulation**:
   Open Isaac Sim and load the `unitree_h1_manipulation` scene.

## Running the Controllers

1. **Launch the Manipulation Suite**:
   ```bash
   ros2 launch humanoid_manipulation manipulation.launch.py
   ```

2. **Move the Arm to a Pose**:
   ```bash
   ros2 topic pub --once /arm/target_pose geometry_msgs/PoseStamped "{pose: {position: {x: 0.5, y: 0.0, z: 0.5}}}"
   ```

3. **Grasp an Object**:
   ```bash
   ros2 topic pub --once /hand/grasp_command std_msgs/Int8 "{data: 1}"
   ```

## Verifying Force Control

1. **Set Low Stiffness**:
   ```bash
   ros2 param set /force_controller stiffness 100.0
   ```
2. **Push the arm** in simulation and observe the compliant response.
