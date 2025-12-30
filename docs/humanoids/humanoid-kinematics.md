---
sidebar_position: 1
title: Humanoid Kinematics
---

# Humanoid Kinematics

Kinematics is the study of motion without considering the forces that cause it. For a humanoid robot, this involves understanding how the joints (degrees of freedom) relate to the position and orientation of the robot's body parts (links) in space.

## Frame Relationships and Articulation Trees

A humanoid robot is modeled as an **articulation tree** (also called a kinematic tree).

- **Links**: Rigid segments of the robot (for example, torso, upper arm, foot)
- **Joints**: Connections between links that allow motion (for example, shoulder, knee)
- **Root**: The base of the tree. In humanoids this is often a *floating base* (the pelvis), meaning it can move freely in six degrees of freedom

Each link has its own coordinate frame. Kinematics provides the transformations required to convert coordinates between frames, such as from a camera frame to a hand frame.

## Pinocchio Library Integration

In this course, we use the **Pinocchio** library, a high-performance C++ library with Python bindings designed for rigid-body kinematics and dynamics.

### Integration Patterns

#### 1. Loading the Model

Pinocchio can load robot descriptions from URDF or USD files.

```python
import pinocchio as pin
model = pin.buildModelFromUrdf("robot.urdf")
