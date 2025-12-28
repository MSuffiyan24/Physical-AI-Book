---
sidebar_position: 4
title: ROS 2 Bridge
---

# ROS 2 Integration & Action Graphs

Isaac Sim communicates with the rest of your Physical AI stack (ROS 2) using the built-in **ROS 2 Bridge**.

## Configuring the Action Graph

The Action Graph is a visual programming environment used to map simulation events to ROS 2 topics.

### Creating a Global Bridge
1.  Go to `Window` -> `Visual Scripting` -> `Action Graph`.
2.  Create a new graph (e.g., `/World/PushGraph`).
3.  **Add Nodes**:
    -   **On Playback Tick**: Triggers the graph every frame.
    -   **ROS 2 Context**: Defines the ROS domain.
    -   **ROS 2 Publish Clock**: Syncs simulation time with ROS 2.
    -   **ROS 2 Publish Joint States**: Maps robot joint positions to `/joint_states`.
    -   **ROS 2 Subscribe Joint Position**: Listens for commands on `/joint_command`.

## Joint State Integration

To publish the humanoid's state:
1.  Add a **ROS 2 Publish Joint States** node to your graph.
2.  Drag your robot Prim (the Articulation Body) into the **targetPrim** field.
3.  Set the **topicName** to `/joint_states`.

## Command Subscription

To control the humanoid from a ROS 2 node:
1.  Add a **ROS 2 Subscribe Joint Position** node.
2.  Connect it to an **Articulation Controller** node.
3.  Target your robot Prim.
4.  Set the **topicName** to your preferred command topic (e.g., `/humanoid/cmd_pos`).

## Testing the Bridge
Open a terminal inside your [Isaac ROS Docker](./isaac-ros-docker.md) container and run:
```bash
ros2 topic echo /joint_states
```
You should see a stream of joint names and positions.
