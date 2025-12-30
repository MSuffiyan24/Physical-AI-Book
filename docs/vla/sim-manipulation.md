# Isaac Sim Tasks

This module demonstrates grounding VLA models in a physical simulation using **NVIDIA Isaac Sim**.

## Scene Setup: The "Red Cube" Task

The goal is to provide the robot with a simple manipulation environment to test zero-shot language grounding.

1.  **Open Isaac Sim**: Launch the simulator from the Omniverse Launcher.
2.  **Load Robotic Arm**: Use the "Create" menu to add a **Franka Emika Panda** or **Universal Robot UR10**.
3.  **Add Environment**:
    - Add a `GroundPlane`.
    - Add a `Table` in front of the robot.
    - Add a `Cube` on the table and change its color to Red.

## ROS 2 Bridge Configuration

To connect Isaac Sim to the VLA node, we must enable the ROS 2 Bridge.

### 1. Enable Extension
Go to `Window` -> `Extensions` and search for `omni.isaac.ros2_bridge`. Ensure it is enabled.

### 2. Publish Camera Data
Add a **Camera** to the scene, positioned to see the table and the robot arm.
- Use the **Action Graph** to create an `Isaac Create Render Product` node.
- Connect it to a `ROS2 Publish Image` node.
- Set the topic to `/camera/image_raw`.

### 3. Subscribe to Actions
- Use the Action Graph to create a `ROS2 Subscribe Joint State` node.
- Set the topic to `/joint_commands`.
- Connect it to the robot's `Articulation Controller`.

## Running the Evaluation

Once the scene is set up and the bridge is active:
1. Start the VLA node.
2. Send the command: "Pick up the red cube."
3. Observe the robot's behavior in simulation.