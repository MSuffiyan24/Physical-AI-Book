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

$$\min_{u} \| Ax - b \|^2$$
$$\text{subject to } Cx \leq d$$

where $u$ is the control input (torques or accelerations). This allows the robot to find the "best" joint movements that satisfy all safety constraints and prioritize balance.

## Null-Space Projection

If we have a primary task $J_1 \dot{q} = v_1$, the solution is $\dot{q} = J_1^{\dagger} v_1 + (I - J_1^{\dagger} J_1) \dot{q}_0$. The term $(I - J_1^{\dagger} J_1)$ is the **Null-Space Projector**, ensuring that any secondary motion $\dot{q}_0$ does not change the result of the first task.
