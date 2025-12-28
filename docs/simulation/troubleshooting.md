---
sidebar_position: 5
title: Troubleshooting
---

# Troubleshooting Simulation

## Hardware Requirements

Robotics simulation (especially high-fidelity Unity simulations) can be resource-intensive. Below are the recommended minimal and ideal hardware specifications.

### Minimal Requirements
- **CPU**: 4-core processor (Intel i5 or equivalent)
- **RAM**: 8 GB
- **GPU**: Integrated graphics with OpenGL 3.3 support (Limited to basic Gazebo worlds)
- **Storage**: 10 GB available space

### Recommended Requirements (Physical AI & Humanoids)
- **CPU**: 8-core processor (Intel i7/i9 or AMD Ryzen 7/9)
- **RAM**: 16 GB or 32 GB
- **GPU**: Dedicated NVIDIA GPU (RTX 3060 or higher) with 6 GB+ VRAM. Required for hardware-accelerated rendering and deep learning workflows.
- **OS**: Ubuntu 22.04/24.04 (Native or WSL2) or Windows 10/11.

## GPU Driver Issues

### Linux / WSL2
If you are using WSL2, ensure you have the latest NVIDIA drivers installed on your **Windows host**. WSL2 will automatically leverage the host GPU.

Verify GPU access in WSL2:
```bash
nvidia-smi
```

## Bridge Troubleshooting

### Unity Connection Indicator is Red
- **IP Mismatch**: Ensure the IP in Unity's ROS Settings matches the result of `hostname -I` in WSL2.
- **Firewall**: Windows Firewall might block incoming TCP connections on port 10000. Add an inbound rule to allow it.
- **Endpoint Not Running**: Verify `ros_tcp_endpoint` is running and showing `Starting server on...`.

### Message Lag or Desync
- **Time Scaling**: If Unity is running at a different time scale than ROS 2, sensor data may lag. Ensure `use_sim_time` is handled correctly.
- **Network Congestion**: High-bandwidth data like raw images can saturate the TCP link. Consider using compressed image formats.
