---
sidebar_position: 2
title: Overview
---

# ROS 2 Overview

Introduction to the Robot Operating System 2.

## Why ROS 2?

- Real-time support
- Security
- Multi-robot systems

## Standard Package Structure

For this course, we use a standardized ROS 2 package structure. You can find examples in the `docs/ros2/physical_ai_examples` directory.

### Building the Examples

To build the example package, follow these steps in your ROS 2 workspace:

```bash
# 1. Create a workspace if you don't have one
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws/src

# 2. Copy the example package (adjust path as needed)
cp -r /path/to/physical-ai-book/docs/ros2/physical_ai_examples .

# 3. Build the package
cd ~/ros2_ws
colcon build --packages-select physical_ai_examples

# 4. Source the workspace
source install/setup.bash
```

### Running a Node

Once built, you can run the minimal publisher:

```bash
ros2 run physical_ai_examples minimal_publisher
```

## Configuring Nodes via YAML

In complex robotic systems, hardcoding parameters is discouraged. We use YAML files to manage configuration.

### Example `params.yaml`
```yaml
/minimal_publisher:
  ros__parameters:
    publish_frequency: 10.0
    message_content: "Hello from Physical AI Book!"
    use_simulation_time: true
```

### Loading Parameters
To run a node with a parameter file:
```bash
ros2 run physical_ai_examples minimal_publisher --ros-args --params-file path/to/params.yaml
```

---
**Next Step**: [Nodes, Topics, and Services](./nodes-topics-services.md)
