---
sidebar_position: 5
title: Perception GEMs
---

# Isaac ROS Perception GEMs

Isaac ROS is a collection of hardware-accelerated ROS 2 packages (GEMs) that offload heavy compute tasks (computer vision, mapping, odometry) to the NVIDIA GPU.

## 1. NvBlox Walkthrough (3D Mapping)

NvBlox is a GPU-accelerated package for real-time 3D reconstruction and obstacle avoidance using depth camera data.

1.  **Launch the Container**: Enter your `isaac_ros_common` dev container.
2.  **Install Dependencies**:
    ```bash
    sudo apt-get install ros-${ROS_DISTRO}-isaac-ros-nvblox
    ```
3.  **Run Example**:
    ```bash
    ros2 launch isaac_ros_nvblox_bringup nvblox_sim.launch.py
    ```
4.  **Verification**: Open RViz2 and add the `nvblox_mesh` display. You should see a high-resolution 3D mesh being built from the Isaac Sim camera feed.

## 2. AprilTag Detection Example

AprilTags are robust visual markers used for robot localization and object tracking.

1.  **Setup Scene**: Place an AprilTag (Family: `Tag36h11`) in your Isaac Sim stage.
2.  **Launch Node**:
    ```bash
    ros2 launch isaac_ros_apriltag isaac_ros_apriltagutils.launch.py
    ```
3.  **Output**: The node will publish the detected tag's ID and Pose to the `/tf` topic.

## 3. Benchmarking: CPU vs GPU

To understand the value of hardware acceleration, we can compare standard ROS 2 nodes with Isaac ROS GEMs.

### Comparison Table
| Task | CPU Node (OpenCV) | Isaac ROS GEM (GPU) |
|------|-------------------|---------------------|
| AprilTag Detection | ~15 FPS | >60 FPS |
| Stereo Disparity | ~10 FPS | >100 FPS |
| 3D Reconstruction | Not feasible in real-time | Real-time (NvBlox) |

### Verifying GPU Offload
While an Isaac ROS node is running, monitor GPU usage on your host machine:
```bash
watch -n 1 nvidia-smi
```
You should see the "GPU-Util" percentage increase and the process name appearing in the process list.
