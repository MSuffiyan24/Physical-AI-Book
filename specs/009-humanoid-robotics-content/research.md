# Research & Technical Decisions: Humanoid Robotics Module

**Feature**: 009-humanoid-robotics-content
**Date**: 2025-12-28

## Technical Decisions

### Kinematics Library
- **Decision**: Use **Pinocchio** (Python bindings).
- **Rationale**: Pinocchio is significantly faster than KDL and is the industry standard for modern humanoid robotics research (used in ANYmal, Talos, etc.). It has excellent support for analytical and numerical IK and handles URDF/USD formats natively.
- **Alternatives**: 
    - *PyKDL*: Reliable but slower and less feature-rich for whole-body dynamics.
    - *MoveIt 2 (Python)*: Too high-level for teaching fundamental frame math.

### Locomotion Model
- **Decision**: **Linear Inverted Pendulum Model (LIPM)**.
- **Rationale**: LIPM provides a closed-form solution for ZMP-based gait generation, making it the perfect teaching tool for undergraduate/graduate intro courses.
- **Alternatives**: 
    - *Centroidal Dynamics*: More accurate but significantly more complex mathematically.

### Whole-Body Control (WBC)
- **Decision**: **Hierarchical Task-Space Optimization**.
- **Rationale**: Teaches the concept of "null-space" where low-priority tasks (e.g., arm waving) do not interfere with high-priority tasks (e.g., balance).
- **Implementation**: Will use a simple Quadratic Programming (QP) formulation in Python.

## Unknowns Resolved
- **Torque vs Position Control**: Isaac Sim supports both. We will focus on Torque control for WBC modules to teach realistic humanoid dynamics.
- **Contact Estimation**: For simple walking, we will assume rigid contacts and use the ground truth from simulation, then introduce contact sensors in the advanced section.

## Integration Patterns
- **ROS 2 Integration**: Use `sensor_msgs/JointState` for state and `std_msgs/Float64MultiArray` for joint torques.
- **Simulation**: Target Isaac Sim for dynamics and RViz for kinematic visualization.
