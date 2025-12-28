---
sidebar_position: 3
title: Bipedal Locomotion
---

# Humanoid Bipedal Locomotion

Locomotion allows a humanoid to navigate its environment. Walking is essentially a cycle of falling and catching oneself.

## Walking Pattern Generation (LIPM)

The **Linear Inverted Pendulum Model (LIPM)** is the industry standard for intro humanoid gait generation. It assumes the CoM moves at a constant height $z_c$.

The state equations are:
$$\ddot{x} = \frac{g}{z_c} (x - x_{zmp})$$

Because these equations are linear, they have a closed-form solution, allowing us to plan trajectories that start at one footprint and end at the next while keeping the ZMP stable.

## Footstep Planning

A footstep planner generates a sequence of discrete targets $(x, y, \theta)$ for the robot's feet based on a target velocity.
- **Swing Phase**: One leg moves to the next target.
- **Stance Phase**: The other leg remains fixed, supporting the weight.

## Swing-Leg Trajectory Generation

The swing leg must lift off the ground, follow a smooth curve (usually a cycloid or polynomial), and land softly.
- **Lift-off**: Vertical acceleration to clear obstacles.
- **Mid-swing**: Maximum forward velocity.
- **Landing**: Zero vertical velocity to minimize impact forces.

## Impact Stability and Landing Control

Landing is the most unstable part of the gait cycle. 
- **Contact Estimation**: Using IMU and Force-Torque (FT) sensors to detect when the foot hits the ground.
- **Active Compliance**: Adjusting joint torques upon impact to absorb energy and maintain balance.
- **Landing Control**: Small adjustments to foot orientation to ensure full contact with uneven terrain.
