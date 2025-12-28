---
sidebar_position: 2
title: Isaac ROS Docker
---

# Isaac ROS Docker Environment

To leverage hardware-accelerated perception (GEMs), we use the `isaac_ros_common` Docker-based development environment. This ensures a consistent workspace with all CUDA and ROS 2 dependencies pre-configured.

## Setting Up `isaac_ros_common`

1.  **Clone the Repository**:
    ```bash
    mkdir -p ~/workspaces/isaac_ros_ws/src
    cd ~/workspaces/isaac_ros_ws/src
    git clone https://github.com/NVIDIA-ISAAC-ROS/isaac_ros_common.git
    ```

2.  **Configure Docker**:
    Ensure you have followed the **NVIDIA Container Toolkit** installation steps in the [Isaac Sim Setup guide](./isaac-sim-setup.md).

3.  **Run the Dev Container**:
    ```bash
    cd ~/workspaces/isaac_ros_ws/src/isaac_ros_common
    ./scripts/run_dev.sh
    ```
    This script will build (if first time) and launch a Docker container with GPU access enabled.

4.  **Verify Hardware Acceleration**:
    Inside the container terminal, run:
    ```bash
    /usr/bin/nvidia-smi
    ```
    If you see your GPU, hardware acceleration is working inside the container.

## Docker-to-Host Networking

By default, `isaac_ros_common` uses the `--net=host` flag. This means the container shares the network stack with your workstation.

### Troubleshooting Network Issues
-   **No Topics Visible**: If you cannot see ROS 2 topics from Isaac Sim inside the Docker container, ensure both are using the same **ROS_DOMAIN_ID**.
    ```bash
    export ROS_DOMAIN_ID=30  # Run this in both host and container
    ```
-   **FastDDS Configuration**: Sometimes the default DDS settings prevent discovery across the Docker boundary. Ensure your host machine's firewall is not blocking internal bridge traffic.
-   **Host IP Check**: In Isaac Sim's Action Graph, use `127.0.0.1` for the ROS 2 Bridge if running on the same machine.
