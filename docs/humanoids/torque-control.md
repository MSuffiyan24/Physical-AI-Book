---
sidebar_position: 4
title: Torque Control
---

# Torque Control for Humanoid Robots

Torque control is a low-level control strategy where joint torques are commanded directly instead of positions or velocities. This approach provides precise force interaction, compliance, and dynamic consistency, which are critical for humanoid robots.

## Why Torque Control Matters

Torque control enables:

- Compliance during contact with the environment
- Accurate force tracking
- Safer interaction with humans
- Dynamic walking and manipulation

Position control alone cannot safely handle impacts or external disturbances.

## Robot Dynamics Overview

The full rigid-body dynamics of a humanoid robot can be written in generalized coordinates as:

```text
tau = M(q) * q_ddot + C(q, q_dot) * q_dot + g(q) + tau_ext
