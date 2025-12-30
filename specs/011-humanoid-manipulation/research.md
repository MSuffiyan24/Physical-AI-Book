# Research: Humanoid Manipulation Module

## Decision: Robot Model - Unitree H1
**Decision**: Use **Unitree H1** as the primary humanoid platform for the module.
**Rationale**: The Unitree H1 is a widely accessible, modern humanoid with robust community support, standard URDFs, and excellent integration with NVIDIA Isaac Sim and ROS 2. It provides a realistic 7-DoF arm configuration.
**Alternatives considered**: 
- *Tesla Optimus Gen 2*: Rejected due to lack of official public URDF/API access.
- *Panda + Hand*: Rejected as it lacks the "humanoid" form factor requested in the spec.

## Decision: Force Control Strategy - Task-space Impedance Control
**Decision**: Implement **Task-space Impedance Control**.
**Rationale**: Impedance control is the industry standard for safe humanoid-environment interaction. It allows the robot to behave like a mass-spring-damper system in Cartesian space, making it robust to contact and easy to tune for "soft" tasks.
**Alternatives considered**:
- *Joint Torque Control*: Too low-level for an educational module; requires complex gravity compensation.
- *Hybrid Force/Motion Control*: Difficult to switch between modes and can be unstable during contact transitions.

## Decision: Hand Complexity - 3-Finger Underactuated
**Decision**: Use a **3-finger underactuated hand** model (e.g., Robotiq style).
**Rationale**: 3-finger hands provide the best balance between grasping versatility (power grasps, pinch grasps) and control simplicity. Underactuated designs simplify the control logic while maintaining high performance on common object shapes.
**Alternatives considered**:
- *5-Finger Anthropomorphic*: High DoF count makes it overwhelming for an introductory manipulation module.
- *2-Finger Parallel*: Too restrictive for humanoid manipulation (limited "hand-like" capability).

## Best Practices: ROS 2 & Pinocchio
- **Pinocchio**: Use Pinocchio for fast, C++ based analytical and numerical IK.
- **MoveIt 2**: Utilize MoveIt 2 for higher-level motion planning and collision avoidance.
- **Isaac Sim**: Leverage the `omni.isaac.ros2_bridge` for high-fidelity physics and sensor simulation.
