---
sidebar_position: 7
title: Navigation2
---

# Navigation2 (Nav2)

Navigation2 (Nav2) is the standard navigation stack for ROS 2. It moves a robot from point A to point B safely, avoiding obstacles.

## Architecture

Nav2 is built on Behavior Trees (BT) and comprises several servers:

```mermaid
graph TD
    A[BT Navigator] -->|Action| B[Planner Server]
    A -->|Action| C[Controller Server]
    A -->|Action| D[Recovery Server]
    B -->|Compute Path| E[Global Costmap]
    C -->|Compute Velocity| F[Local Costmap]
```

### Key Components

- **BT Navigator**: The "brain" that orchestrates the navigation task using a Behavior Tree XML.
- **Planner Server (Global Planner)**: Computes a path from start to goal (e.g., A* or Dijkstra) using the Global Costmap.
- **Controller Server (Local Planner)**: Follows the path and avoids dynamic obstacles (e.g., DWB, MPPI) using the Local Costmap.
- **Costmaps**: 2D grids representing the environment (Occupancy Grid).
    - **Global Costmap**: Static map of the building.
    - **Local Costmap**: Sliding window around the robot, updated by sensors.

## Integration

To use Nav2 with your robot, you typically need:
1.  A valid TF tree (map -> odom -> base_link).
2.  Laser scan or point cloud data.
3.  An Odometry source.
4.  A configured `nav2_params.yaml` file.
