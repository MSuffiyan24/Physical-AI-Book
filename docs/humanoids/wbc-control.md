---
sidebar_position: 4
title: Whole-Body Control
---

# Whole-Body Control (WBC)

Whole-Body Control coordinates all degrees of freedom (DOF) of a humanoid to satisfy multiple, often conflicting, tasks simultaneously (e.g., reaching for a door while maintaining balance).

## Hierarchical Task-Space Optimization

WBC typically uses a hierarchy of tasks. Higher-priority tasks are solved first, and lower-priority tasks are solved in the **null-space** of the higher-priority ones.

1.  **Level 0: Physical Constraints**: Joint limits, torque limits, self-collision avoidance.
2.  **Level 1: Balance (ZMP/CoM)**: Maintaining the center of mass within the support polygon.
3.  **Level 2: Interaction**: Moving the hands or head to track a target.
4.  **Level 3: Posture**: Returning the joints to a "neutral" configuration.

## Quadratic Programming (QP) Solvers

Most modern WBC systems formulate the control problem as a **Quadratic Program (QP)**:
The whole-body control torque is computed as:

### Mathematical Model

```math
Δq = J_pinv(q) * error
```

Where:
- Δq : joint update vector
- J_pinv : pseudo-inverse Jacobian
- error : task-space error

where the null-space term enforces secondary objectives.


where $u$ is the control input (torques or accelerations). This allows the robot to find the "best" joint movements that satisfy all safety constraints and prioritize balance.

## Null-Space Projection

In whole-body control, tasks are often prioritized.

```text
Primary task:
J1 * q_dot = v1

Solution:
q_dot = J1_pinv * v1 + (I - J1_pinv * J1) * q_dot_secondary
```

Where:
- `J1` is the primary task Jacobian  
- `J1_pinv` is the pseudoinverse of the Jacobian  
- `I` is the identity matrix  
- `q_dot_secondary` is motion in the null space  

The null-space projector `(I - J1_pinv * J1)` guarantees that secondary motions do not interfere with the primary task.

