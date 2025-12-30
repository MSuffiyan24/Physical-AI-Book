# Physical AI Examples

This ROS 2 package contains examples for the Physical AI & Humanoid Robotics course.

## Contents

### Nodes

- **minimal_publisher**: Publishes string messages to `/topic`.
- **minimal_subscriber**: Subscribes to `/topic`.
- **simple_action_server**: Computes Fibonacci sequence (Action Server).
- **simple_action_client**: Sends goals to Fibonacci Action Server.
- **simple_service_server**: Adds two integers (Service Server).
- **simple_service_client**: Sends requests to AddTwoInts Service Server.
- **param_node**: Demonstrates parameter declaration and retrieval.
- **vla_planner**: A conceptual VLA planning node that subscribes to images and publishes task goals.

### Launch Files

- **multi_node_launch.py**: Starts `simple_service_server` and `param_node` together.

## Usage

Build the package:

```bash
colcon build --packages-select physical_ai_examples
source install/setup.bash
```

Run a node:

```bash
ros2 run physical_ai_examples minimal_publisher
```
