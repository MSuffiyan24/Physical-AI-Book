---
sidebar_position: 2
title: Parameters
---

# Parameters

Parameters allow you to configure nodes at startup or runtime without changing the code. They are key-value pairs (e.g., integer, string, double).

## CLI Tools

- `ros2 param list`: List all available parameters.
- `ros2 param get <node_name> <param_name>`: Get a parameter value.
- `ros2 param set <node_name> <param_name> <value>`: Set a parameter value.
- `ros2 param dump <node_name>`: Dump all parameters of a node to a YAML file.

## YAML Configuration

You can load parameters from a `.yaml` file:

```yaml
/my_node:
  ros__parameters:
    my_str_param: "Loaded from YAML"
    my_int_param: 100
```

## Python API

In `rclpy`, you declare parameters in `__init__`:

```python
self.declare_parameter('my_param', 'default_value')
```

And retrieve them:

```python
val = self.get_parameter('my_param').get_parameter_value().string_value
```

## Example

We have provided a `param_node` in `physical_ai_examples` that logs its parameters every 2 seconds.

### Running with Arguments

```bash
ros2 run physical_ai_examples param_node --ros-args -p my_str_param:="Changed via CLI" -p my_int_param:=99
```
