# Arm Control & Inverse Kinematics (IK)

This module handles the Cartesian control of the Unitree H1's arms using the Pinocchio library for high-speed IK solving.

## IK Solving with Pinocchio

We use numerical IK to find joint configurations that reach a target 6D pose (position + orientation).

### Configuration
The `IKSolver` class wraps Pinocchio's numerical integration method.
- **Backend**: Pinocchio
- **DoF**: 7 (per arm)
- **Target Message**: `geometry_msgs/PoseStamped`

## Arm Controller Node

The `arm_controller` node subscribes to target poses and publishes joint commands.

### Usage
```bash
# Launch the arm controller
ros2 run humanoid_manipulation arm_controller
```

### Sending Targets
```bash
ros2 topic pub --once /arm/target_pose geometry_msgs/PoseStamped "{pose: {position: {x: 0.5, y: -0.2, z: 1.0}}}"
```

## Trajectory Execution
Smooth motion is achieved by interpolating between the current joint state and the IK solution.
- **Interpolation**: Linear or cubic splines.
- **Safety**: Velocity and acceleration limits are enforced at the controller level.
