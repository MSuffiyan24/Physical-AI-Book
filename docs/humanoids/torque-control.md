---
sidebar_position: 5
title: Torque Control
---

# Humanoid Torque Control

Advanced humanoids often use **Torque Control** (or Effort Control) instead of Position Control. This allows for natural compliance and safety when interacting with humans.

## Effort Interfaces

In ROS 2 Control and Isaac Sim, the effort interface allows you to send raw torque values directly to the robot's motors.

```python
# Conceptual torque command
torques = compute_wbc_output()
node.publish_effort(torques)
```

## Gravity Compensation

A humanoid robot is heavy. To prevent it from collapsing under its own weight, we must calculate the torques required to cancel out gravity.

In Pinocchio:
```python
tau_gravity = pin.computeGeneralizedGravity(model, data, q)
```

## PD+ Control

A common torque control law is **PD+ Control**, which combines a Feedback loop (PD) with a Feedforward term (Gravity/Dynamics).

$$\tau = \tau_{ff} + K_p (q_{des} - q) + K_d (\dot{q}_{des} - \dot{q})$$

Where $\tau_{ff}$ includes gravity compensation and Coriolis forces.
