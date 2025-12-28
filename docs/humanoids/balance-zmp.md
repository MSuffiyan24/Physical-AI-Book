---
sidebar_position: 2
title: Balance & Stability
---

# Humanoid Balance and Stability

Balance is the most fundamental challenge in bipedal robotics. Unlike wheeled robots, humanoids must actively control their body to avoid falling.

## Center of Mass (CoM)

The **Center of Mass (CoM)** is the unique point where the weighted relative position of the distributed mass sums to zero. For a humanoid to be statically stable, the vertical projection of its CoM must lie within its Support Polygon.

## Support Polygon

The **Support Polygon** is the convex hull of the points where the robot's feet contact the ground.
- **Single Support**: Support polygon is the footprint of one foot.
- **Double Support**: Support polygon is the convex hull encompassing both feet and the space between them.

## Zero Moment Point (ZMP)

While CoM is sufficient for static balance, dynamic balance requires the **Zero Moment Point (ZMP)**. The ZMP is the point on the ground where the total inertia forces and gravity are balanced by the ground reaction forces, resulting in no net horizontal moment.

### Stability Criteria
A humanoid is dynamically stable if the **ZMP remains strictly inside the Support Polygon**. If the ZMP reaches the edge, the robot is on the verge of tipping over.

## Mathematical Formulation

The ZMP coordinates $(x_{zmp}, y_{zmp})$ can be approximated using the Linear Inverted Pendulum Model (LIPM) equations:

$$x_{zmp} = x_{com} - \frac{z_{com}}{g} \ddot{x}_{com}$$
$$y_{zmp} = y_{com} - \frac{z_{com}}{g} \ddot{y}_{com}$$

where $z_{com}$ is the height of the CoM and $g$ is gravity.
