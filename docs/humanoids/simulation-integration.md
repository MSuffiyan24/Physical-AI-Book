# Simulation Integration: NVIDIA Isaac Sim & Unitree H1

To test humanoid manipulation, we use NVIDIA Isaac Sim with the ROS 2 Bridge enabled.

## Environment Setup

1.  **Launch Isaac Sim**: Start the simulator from the Omniverse Launcher.
2.  **Enable ROS 2 Bridge**: Go to `Window -> Extensions`, search for `omni.isaac.ros2_bridge`, and enable it.
3.  **Load Robot**: Use the `Isaac Assets` to load the **Unitree H1** humanoid.

## ROS 2 Bridge Action Graph

To connect the robot to ROS 2 topics:

### 1. Joint State Publisher
- **Node**: `ROS2 Publish Joint State`
- **Topic**: `/joint_states`
- **Target**: H1 Articulation Root

### 2. Joint Group Controller (Subscriber)
- **Node**: `ROS2 Subscribe Joint State`
- **Topic**: `/joint_commands`
- **Target**: H1 Articulation Root
- **Action**: Map received commands to joint effort/position.

### 3. TF Publisher
- **Node**: `ROS2 Publish Transform Tree`
- **Topic**: `/tf`

## Full System Integration

The complete manipulation pipeline integrates the Arm, Hand, and Force controllers into a single operational unit.

### Pick and Place Pipeline

1.  **Perception**: Identify the object position (x, y, z) in simulation.
2.  **Reach**: Send the target pose to `/arm/target_pose`.
3.  **Approach**: Move the arm 10cm above the object for a safe approach.
4.  **Grasp**: Send `1` to `/hand/grasp_command`.
5.  **Lift**: Raise the arm by 20cm.
6.  **Place**: Move the arm to the target drop location and send `0` to `/hand/grasp_command`.

### Launching the Suite

To run the full integrated system:
```bash
ros2 launch humanoid_manipulation full_manipulation.launch.py
```

This launch file brings up all control nodes and ensures the robot is ready for high-level commands.
