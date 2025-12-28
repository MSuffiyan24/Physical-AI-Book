# Quickstart: ROS 2 Module Content

**Feature**: 006-ros2-module-content

## Prerequisites
- ROS 2 Humble or Jazzy installed
- `colcon` build tool installed (`sudo apt install python3-colcon-common-extensions`)

## Build the Examples

1. Navigate to the ROS 2 workspace root (or creating one):
   ```bash
   mkdir -p ~/ros2_ws/src
   cd ~/ros2_ws/src
   # Symlink or copy the package
   ln -s /path/to/physical-ai-book/docs/ros2/physical_ai_examples .
   ```

2. Build the package:
   ```bash
   cd ~/ros2_ws
   colcon build --packages-select physical_ai_examples
   ```

3. Source the overlay:
   ```bash
   source install/setup.bash
   ```

## Run the Examples

### Action Server/Client
Terminal 1:
```bash
ros2 run physical_ai_examples simple_action_server
```

Terminal 2:
```bash
ros2 run physical_ai_examples simple_action_client
```

### Parameter Node
```bash
ros2 run physical_ai_examples param_node --ros-args -p my_str_param:="Changed"
```

### Launch File
```bash
ros2 launch physical_ai_examples multi_node_launch.py
```
