# Quickstart: Simulation Environment

**Feature**: 007-simulation-module-content

## Prerequisites
- ROS 2 Jazzy or Humble installed.
- Unity Hub installed (for Unity tests).

## Verification: Gazebo (Harmonic)

1. **Install Gazebo**:
   ```bash
   sudo apt-get update
   sudo apt-get install ros-${ROS_DISTRO}-ros-gz
   ```

2. **Launch a Test World**:
   ```bash
   ros2 launch ros_gz_sim gz_sim.launch.py gz_args:="empty.sdf"
   ```
   *Success*: An empty 3D world window opens.

## Verification: Unity Bridge

1. **Install ROS-TCP-Endpoint**:
   ```bash
   sudo apt-get install ros-${ROS_DISTRO}-ros-tcp-endpoint
   ```

2. **Start the Endpoint**:
   ```bash
   ros2 run ros_tcp_endpoint default_server_endpoint --ros-args -p ROS_IP:=0.0.0.0
   ```
   *Success*: Output shows `Starting server on ...:10000`.

3. **Unity Test**:
   - Open Unity Project.
   - Menu: `Robotics -> ROS Settings`.
   - Set IP to your WSL2/Linux IP.
   - Click "Test Connection" (if available) or Play the scene.
   - *Success*: Connection indicator in Unity turns blue/green.
