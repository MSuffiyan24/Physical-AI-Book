---
sidebar_position: 1
title: Humanoid Kinematics
---

# Humanoid Kinematics

Kinematics is the study of motion without considering the forces that cause it. For a humanoid robot, this involves understanding how the joints (degrees of freedom) relate to the position and orientation of the robot's body parts (links) in space.

## Frame Relationships and Articulation Trees

A humanoid robot is modeled as an **Articulation Tree** (or Kinematic Tree). 
- **Links**: The rigid segments of the robot (e.g., torso, upper arm, foot).
- **Joints**: The connections between links that allow motion (e.g., shoulder, knee).
- **Root**: The base of the tree. For humanoids, this is often a "Floating Base" (the pelvis), meaning it can move freely in 6D space.

Each link has its own coordinate frame. Kinematics allows us to transform coordinates from one frame to another (e.g., from the camera frame to the hand frame).

## Pinocchio Library Integration

In this course, we use the **Pinocchio** library, a high-performance C++ library with Python bindings designed for rigid body dynamics.

### Integration Patterns

1.  **Loading the Model**: Pinocchio can load robot descriptions from URDF or USD files.
    ```python
    import pinocchio as pin
    model = pin.buildModelFromUrdf("robot.urdf")
    ```

2.  **Data Creation**: Pinocchio separates the constant model data from the varying state data.
    ```python
    data = model.createData()
    ```

3.  **State Representation**:
    - `q`: Joint positions (configuration vector).
    - `v`: Joint velocities (tangent vector).
    - `a`: Joint accelerations.

## Forward Kinematics (FK)

Forward Kinematics is the process of calculating the position and orientation (pose) of any part of the robot given its joint configurations.

In Pinocchio, this is a two-step process:
1.  Compute the joint placements in the local frame.
2.  Update the frame placements to get the global world-frame poses.

```python
pin.forwardKinematics(model, data, q)
pin.updateFramePlacements(model, data)

# Get the pose of a specific frame by index
frame_id = model.getFrameId("hand_link")
pose = data.oMf[frame_id]
print(f"Hand Position: {pose.translation}")
```

## Numerical Inverse Kinematics (IK) Walkthrough

Inverse Kinematics is the "inverse" problem: given a desired pose for the hand or foot, what should the joint angles `q` be? For complex humanoid chains, we use numerical optimization.

### The Jacobian Matrix
The Jacobian $J(q)$ relates joint velocities to end-effector velocities: $\dot{x} = J(q) \dot{q}$. 

### The Gauss-Newton Algorithm
We can iteratively move towards the target using the pseudo-inverse of the Jacobian:
$\Delta q = J(q)^{\dagger} \text{error}$

```python
# Desired target pose
target_pose = pin.SE3(np.eye(3), np.array([0.5, 0.2, 0.8]))

# Optimization loop
for i in range(MAX_ITERATIONS):
    pin.forwardKinematics(model, data, q)
    pin.updateFramePlacements(model, data)
    
    current_pose = data.oMf[frame_id]
    error_se3 = current_pose.actInv(target_pose)
    error = pin.log6(error_se3).vector
    
    if np.linalg.norm(error) < EPSILON:
        break
        
    J = pin.computeFrameJacobian(model, data, q, frame_id)
    q = pin.integrate(model, q, np.linalg.pinv(J) @ error * STEP_SIZE)
```
