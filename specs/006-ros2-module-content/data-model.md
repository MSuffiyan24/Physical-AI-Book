# Data Model & Interfaces: ROS 2 Module Content

**Feature**: 006-ros2-module-content
**Date**: 2025-12-28

## Documentation Entities

These entities represent the new Markdown files to be added to `docs/ros2/`.

| Filename | Title | Key Sections | Status |
|----------|-------|--------------|--------|
| `actions.md` | ROS 2 Actions | Concept, Server/Client, Goal Cycle, CLI | New |
| `parameters.md` | Parameters & Configuration | Concept, YAML files, CLI, Python API | New |
| `launch.md` | Launch System | Python Launch files, Arguments, Inclusion | New |
| `urdf-tf2.md` | URDF & TF2 | Robot Description, Joint States, TF Tree | New |
| `ros2-control.md` | ROS 2 Control Overview | Architecture, Hardware Interface, Controllers | New |
| `nav2-overview.md` | Navigation2 Overview | Behavior Trees, Planners, Costmaps | New |

## Code Entities (Interfaces)

These entities represent the new Python scripts and launch files in `physical_ai_examples`.

### 1. Custom Action Server
- **File**: `physical_ai_examples/simple_action_server.py`
- **Class**: `FibonacciActionServer(Node)`
- **Interface**:
    - **Action Type**: `example_interfaces/action/Fibonacci` (Standard ROS 2 example type to avoid creating custom msgs for now)
    - **Goal**: `order` (int32)
    - **Feedback**: `sequence` (int32[])
    - **Result**: `sequence` (int32[])
- **Logic**: Computes Fibonacci sequence with a 1-second delay per step to demonstrate long-running tasks.

### 2. Custom Action Client
- **File**: `physical_ai_examples/simple_action_client.py`
- **Class**: `FibonacciActionClient(Node)`
- **Interface**:
    - **Sends Goal**: `order=10`
    - **Callbacks**: `goal_response_callback`, `feedback_callback`, `get_result_callback`

### 3. Parameterized Node
- **File**: `physical_ai_examples/param_node.py`
- **Class**: `ParameterNode(Node)`
- **Parameters**:
    - `my_str_param` (string, default="Hello")
    - `my_int_param` (int, default=10)
- **Logic**: Logs parameter values on change (callback).

### 4. Service Server (Add if missing from existing)
- **File**: `physical_ai_examples/simple_service_server.py`
- **Class**: `AddTwoIntsServer(Node)`
- **Interface**:
    - **Service Type**: `example_interfaces/srv/AddTwoInts`
    - **Request**: `a` (int), `b` (int)
    - **Response**: `sum` (int)

### 5. Service Client
- **File**: `physical_ai_examples/simple_service_client.py`
- **Class**: `AddTwoIntsClient(Node)`
- **Logic**: Sends async request to server.

### 6. Launch File
- **File**: `launch/multi_node_launch.py`
- **Logic**:
    - Starts `simple_service_server`
    - Starts `param_node` with custom parameters via dictionary
