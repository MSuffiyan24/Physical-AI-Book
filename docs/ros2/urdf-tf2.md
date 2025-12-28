---
sidebar_position: 5
title: URDF and TF2
---

# URDF and TF2

To perform tasks like manipulation or navigation, a robot needs a digital twin that describes its physical structure. In ROS 2, this is handled by **URDF** (Unified Robot Description Format) and **TF2** (Transform Library).

## URDF (Unified Robot Description Format)

URDF is an XML format used to specify the kinematics, dynamics, and visual properties of a robot.

### Core Components

- **Links**: Rigid bodies (e.g., "base_link", "arm_link").
- **Joints**: Connections between links (e.g., "shoulder_joint", "elbow_joint").
- **Visual**: How the robot looks (meshes or primitives).
- **Collision**: Simplified geometry for collision checking.

### Example Snippet

Here is a simple URDF describing two links connected by a fixed joint:

```xml
<?xml version="1.0"?>
<robot name="simple_robot">
  <link name="base_link">
    <visual>
      <geometry>
        <cylinder length="0.6" radius="0.2"/>
      </geometry>
    </visual>
  </link>

  <link name="head_link">
    <visual>
      <geometry>
        <box size="0.2 0.2 0.2"/>
      </geometry>
    </visual>
  </link>

  <joint name="neck_joint" type="fixed">
    <parent link="base_link"/>
    <child link="head_link"/>
    <origin xyz="0 0 0.3" rpy="0 0 0"/>
  </joint>
</robot>
```

## TF2 (Transform Library)

TF2 lets the user keep track of multiple coordinate frames over time. It operates in a distributed nature:

- **Broadcasters**: Nodes that publish the relationship (transform) between two frames.
- **Listeners**: Nodes that receive transforms and can compute the position of one frame relative to another.

### The TF Tree

Frames are organized in a tree structure. For example:
`map` -> `odom` -> `base_link` -> `camera_link`.

`robot_state_publisher` is a standard ROS 2 node that reads a URDF and publishes the static transforms between the robot's links to TF2.

## Visualize in RViz

RViz2 is the standard visualization tool in ROS 2.

1.  Launch `robot_state_publisher` with your URDF.
2.  Start `rviz2`:
    ```bash
    ros2 run rviz2 rviz2
    ```
3.  In RViz, set the "Fixed Frame" to `base_link`.
4.  Add a "RobotModel" display to see your robot.
5.  Add a "TF" display to see the coordinate frames.
