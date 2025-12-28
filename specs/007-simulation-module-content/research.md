# Research & Technical Decisions: Simulation Module

**Feature**: 007-simulation-module-content
**Date**: 2025-12-28

## Technical Decisions

### Gazebo Version
- **Decision**: Target **Gazebo Harmonic** (LTS) as the primary recommendation.
- **Rationale**: ROS 2 Jazzy (released May 2024) defaults to Gazebo Harmonic ("ros_gz" package targets this). It offers the best long-term support alignment.
- **Alternatives**: 
    - *Gazebo Fortress*: Older LTS, widely used but support ends sooner. Compatible with Humble but requires extra configuration for Jazzy.
    - *Gazebo Classic (Citadel/Ignition)*: Deprecated.

### Unity Version
- **Decision**: Recommend **Unity 2022.3 LTS**.
- **Rationale**: The Unity Robotics Hub tools are most stable on the 2022 LTS. While 6000 (Unity 6) is out, 2022.3 is the industry standard for stable simulation pipelines currently.
- **Alternatives**:
    - *Unity 6*: Too new, potentially breaking changes in Robotics Hub.

### ROS-Unity Bridge
- **Decision**: Use **ROS-TCP-Endpoint** (ROS 2 side) and **ROS-TCP-Connector** (Unity side).
- **Rationale**: Official Unity Robotics Hub solution. Low latency, direct TCP connection.
- **Networking**: For WSL2 users, we must document the specific IP configuration (Host IP vs WSL IP) required for the bridge to bind correctly.

## Unknowns Resolved
- **WSL2 Networking**: The bridge needs to listen on `0.0.0.0` inside WSL2 to accept connections from Windows (Unity). The user needs to point Unity to the WSL2 instance's IP address.
- **Sensors**: Gazebo uses `ros_gz_bridge` to expose sensors. Unity uses `Unity.Robotics.ROSTCPConnector.ROSConnection` to publish topics.

## Integration Patterns
- **Gazebo**: Use `ros_gz_sim` and `ros_gz_bridge` launch files.
- **Unity**: Use the `Robotics -> ROS Settings` menu in Unity Editor.
