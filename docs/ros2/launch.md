---
sidebar_position: 4
title: Launch Files
---

# Launch Files

Launch files allow you to start multiple nodes with a single command, handle configuration (parameters), and manage node lifecycles.

In ROS 2, launch files are typically Python scripts (`.launch.py`), but XML and YAML are also supported. We focus on Python as it provides the most flexibility.

## Structure of a Launch File

A standard `.launch.py` file defines a `generate_launch_description()` function that returns a `LaunchDescription` object containing a list of actions (e.g., `Node`).

```python
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='my_package',
            executable='my_node',
            name='custom_node_name'
        )
    ])
```

## Running a Launch File

```bash
ros2 launch <package_name> <launch_file_name>
```

## Example

We have provided a `multi_node_launch.py` in the `physical_ai_examples` package. This launch file starts:
1.  `simple_service_server`
2.  `param_node` (with custom parameters set in the launch file)

### Command

```bash
ros2 launch physical_ai_examples multi_node_launch.py
```
