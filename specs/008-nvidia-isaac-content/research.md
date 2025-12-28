# Research & Technical Decisions: NVIDIA Isaac Module

**Feature**: 008-nvidia-isaac-content
**Date**: 2025-12-28

## Technical Decisions

### Isaac Sim Version
- **Decision**: Target **Isaac Sim 2023.1.1** (or the latest LTS).
- **Rationale**: 2023.1.1 introduced significant improvements in humanoid support and URDF importing. It is the most stable version for educational environments.
- **Alternatives**: 
    - *Isaac Sim 4.0*: Too new, potential documentation mismatches with Isaac ROS.

### Isaac ROS Environment
- **Decision**: Use **Isaac ROS Common Docker** workflow.
- **Rationale**: Standardizes the environment across different host systems (Ubuntu 20.04/22.04). Pre-configures GPU passthrough and ROS 2 Humble/Jazzy dependencies.
- **Alternatives**: 
    - *Native Install*: Prone to dependency conflicts between CUDA versions and ROS 2 libraries.

### URDF to USD Workflow
- **Decision**: Use the **Isaac Sim URDF Importer** extension.
- **Rationale**: Built-in support for joint drive configuration and articulation body creation.
- **Patterns**: Must ensure mesh paths are relative to the URDF to avoid import failures in the USD stage.

### Synthetic Data Generation
- **Decision**: **Omniverse Replicator** (Python API).
- **Rationale**: Industry standard for generating high-quality datasets with automatic labeling.
- **Patterns**: Use the `rep.Randomizer` patterns for humanoid pose and environment randomization.

## Unknowns Resolved
- **Docker to Host Networking**: Isaac ROS Docker containers use `--net=host` by default, which simplifies communication with Isaac Sim on the same machine.
- **ROS 2 Bridge**: The `omni.isaac.ros2_bridge` extension must be enabled via the extension manager.

## Integration Patterns
- **Bidirectional Bridge**: Use Action Graphs for simple topic publishing (e.g., TF, Clock) and Python API for complex humanoid control.
