---
sidebar_position: 5
title: Troubleshooting
---

# Troubleshooting Simulation

## Unity Bridge Connection Fails

- **IP Mismatch**: Verify the IP in Unity matches the WSL2/Linux IP (`hostname -I`).
- **Firewall**: Ensure port `10000` is open on the Windows host.
- **Node Not Running**: Ensure `ros_tcp_endpoint` is running in your ROS 2 terminal.

## Gazebo Crashes or Performance is Poor

- **GPU Drivers**: Ensure you have the latest NVIDIA/AMD drivers installed.
- **WSL2 GUI**: If using WSL2, ensure you have **WSLg** enabled (standard in Windows 11).
- **Headless Mode**: If you don't need visualization, run Gazebo with the `-s` (server-only) flag.

## URDF Import Errors in Unity

- **Missing Meshes**: Ensure mesh paths in the URDF are relative or correctly mapped in the Unity URDF Importer.
- **STL vs Collada**: Unity supports both, but `.dae` (Collada) is generally more stable for visual properties.
