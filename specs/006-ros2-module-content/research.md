# Research & Technical Decisions: ROS 2 Module Content

**Feature**: 006-ros2-module-content
**Date**: 2025-12-28

## Technical Decisions

### ROS 2 Distribution
- **Decision**: Target **ROS 2 Jazzy Jalisco** (LTS, released May 2024) but maintain backward compatibility with **Humble Hawksbill** (LTS, released May 2022) where possible.
- **Rationale**: Jazzy is the latest LTS, offering the longest support window (until 2029). However, many existing physical AI tools (e.g., Isaac Sim) often lag slightly or have established workflows with Humble. By targeting Jazzy but noting Humble differences, we cover both future-proofing and current ecosystem compatibility.
- **Alternatives**: 
    - *Humble only*: Safest for current tools but will be EOL sooner (2027).
    - *Rolling*: Too unstable for educational content.

### Client Library
- **Decision**: Use **rclpy** (Python) exclusively for this module.
- **Rationale**: The book focuses on "Physical AI," which predominantly uses Python (PyTorch, JAX, Hugging Face). Introducing C++ (`rclcpp`) at this stage would increase cognitive load without directly aiding the integration of AI models.
- **Alternatives**: 
    - *rclcpp*: Better performance for low-level control, but steeper learning curve.

### Build System
- **Decision**: Use **colcon** with `ament_python`.
- **Rationale**: Standard build tool for ROS 2. `ament_python` is the correct build type for pure Python packages.

### Directory Structure
- **Decision**: 
    - Documentation: `docs/ros2/*.md`
    - Code: `docs/ros2/physical_ai_examples/` (acting as a standalone ROS 2 package)
- **Rationale**: Keeps the code examples collocated with the documentation in the Docusaurus structure, allowing users to clone the repo and have both the "book" and the "code".

## Unknowns Resolved
- **Environment**: Users will be expected to have a working ROS 2 environment (likely via Docker or native Ubuntu). We will assume standard CLI tools are available.
- **Dependencies**: 
    - `ros2_control`: Need to explain concepts without requiring physical hardware. Will use "mock" hardware interfaces if needed or stick to conceptual overview + simple simulation.
    - `nav2`: Will focus on the architecture and simple TurtleBot3 simulation examples if a robot is needed for context.

## Integration Patterns
- **Launch Files**: Will use Python-based launch files (`.launch.py`) as they are the most flexible and standard for modern ROS 2.
- **Parameters**: Will demonstrate `ros2 param` CLI and YAML loading.
