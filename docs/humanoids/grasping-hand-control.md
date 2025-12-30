# Grasping & Hand Control

This module implements grasping strategies for a 3-finger underactuated humanoid hand in Isaac Sim.

## Hand Configuration
The hand is modeled as a 3-finger gripper with a single actuation signal per finger, allowing it to conform to object shapes.

### Control Modes
1.  **Open**: Fully extend all fingers.
2.  **Close (Power Grasp)**: Wrap all fingers around an object until contact is detected.
3.  **Pinch**: Use index and thumb for precise manipulation.

## Hand Controller Node

The `hand_controller` manages the state of the hand and processes grasp commands.

### ROS 2 Interface
- **Subscription**: `/hand/grasp_command` (`std_msgs/Int8`)
  - `0`: Open
  - `1`: Close (Power)
  - `2`: Pinch

### Grasp Manager
The `grasp_manager.py` utility handles the transition logic and contact force monitoring (if sensors are available).

## Grasping Tutorial
1.  Approach the object using the **Arm Controller**.
2.  Align the palm with the object center.
3.  Send a `1` to `/hand/grasp_command` to execute the grasp.
4.  Lift the object by sending a new target pose to the arm.
