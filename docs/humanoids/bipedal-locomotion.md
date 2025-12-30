---
sidebar_position: 3
title: Bipedal Locomotion
---

# Humanoid Bipedal Locomotion

Locomotion allows a humanoid robot to navigate its environment. Walking can be interpreted as a controlled cycle of falling forward and continuously recovering balance through precise foot placement.

## Walking Pattern Generation (LIPM)

The **Linear Inverted Pendulum Model (LIPM)** is a widely used model for humanoid walking pattern generation. It assumes that the robot’s Center of Mass (CoM) moves at a constant height `z_c` while the body behaves like an inverted pendulum.

The horizontal dynamics of the CoM are governed by the following equation:

```text
x_ddot = (g / z_c) * (x - x_zmp)
