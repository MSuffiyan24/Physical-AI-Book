# Data Model & Interfaces: NVIDIA Isaac Module

**Feature**: 008-nvidia-isaac-content
**Date**: 2025-12-28

## Documentation Entities

| Filename | Title | Key Sections |
|----------|-------|--------------|
| `isaac-sim-setup.md` | Isaac Sim Installation | GPU Drivers, Omniverse Launcher, Extension Management |
| `isaac-ros-docker.md` | Isaac ROS Common | Docker Setup, isaac_ros_common cloning, Dev Container entry |
| `humanoid-import.md` | Humanoid URDF to USD | Importer settings, Articulation Body verification, Joint Drives |
| `ros2-bridge.md` | ROS 2 Integration | Action Graphs, Topic mapping, Service/Action examples |
| `perception-gems.md` | Isaac ROS GEMs | NvBlox, AprilTag detection, Stereo Odometry walkthrough |
| `synthetic-data.md` | Omniverse Replicator | Python API, Randomization, Dataset labeling |

## Technical Entities

### Isaac Sim Articulation (Humanoid)
- **Base Link**: Floating base or fixed depending on test case.
- **Joints**: Articulated joints with `DAMPING` and `STIFFNESS` parameters.
- **Drives**: PD controllers applied to joints for locomotion.

### Replicator Scenario
- **Randomizers**: Light, Position, Pose, Texture.
- **Annotators**: Bounding Box (2D/3D), Semantic Segmentation, Depth.
- **Output**: JSON labels + PNG/NPZ images.

### ROS 2 Bridge (Action Graph)
- **Inputs**: Simulation time, Joint states from Articulation.
- **Outputs**: `/tf`, `/joint_states`, `/camera/image_raw`.
