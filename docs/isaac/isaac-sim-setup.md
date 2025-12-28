---
sidebar_position: 1
title: Isaac Sim Setup
---

# Isaac Sim Setup & Installation

NVIDIA Isaac Sim is a high-fidelity robotics simulation application that leverages NVIDIA Omniverse to provide a photorealistic, physically accurate environment for developing and testing robots.

## Hardware & GPU Requirements

To run Isaac Sim effectively, your workstation MUST meet or exceed the following specifications:

### Minimal Requirements
- **CPU**: 4 cores (Intel Core i7 Gen 10 or equivalent)
- **RAM**: 32 GB
- **GPU**: NVIDIA RTX 3060 (Desktop) or RTX 3070 (Laptop)
- **VRAM**: 8 GB
- **Storage**: 50 GB available space (SSD recommended)
- **OS**: Ubuntu 22.04 / 20.04 Native (WSL2 is supported but may have performance overhead)

### Recommended Requirements (Physical AI & Humanoids)
- **CPU**: 8+ cores (Intel Core i9 Gen 12+ or AMD Ryzen 9)
- **RAM**: 64 GB
- **GPU**: NVIDIA RTX 3080/4080 or higher (Desktop)
- **VRAM**: 12 GB or 16 GB+
- **Storage**: 100 GB available space (NVMe SSD)

## Isaac Sim Installation (Omniverse Launcher)

Follow these steps to install Isaac Sim using the NVIDIA Omniverse Launcher:

1.  **Download Launcher**: Download the [Omniverse Launcher](https://www.nvidia.com/en-us/design-visualization/omniverse/download/) for Linux.
2.  **Install & Login**: Run the installer and log in with your NVIDIA account.
3.  **Install Nucleus**: Go to the **Nucleus** tab and set up a Local Nucleus Service (required for hosting assets like USD files).
4.  **Install Isaac Sim**:
    -   Go to the **Exchange** tab.
    -   Search for **Isaac Sim**.
    -   Click **Install** (select version 2023.1.1 or later).
5.  **First Launch**: Once installed, go to the **Library** tab and click **Launch**. Select **Start Isaac Sim**.

## Extension Management & ROS 2 Bridge

Isaac Sim is modular. Many features, including ROS 2 integration, must be enabled via the **Extension Manager**.

1.  Open Isaac Sim.
2.  Go to `Window` -> `Extensions`.
3.  Search for **ROS 2 Bridge**.
4.  Ensure `omni.isaac.ros2_bridge` is toggled **ON** and set to **Autoload**.
5.  Restart Isaac Sim if prompted.

### Troubleshooting Bridge Startup
If the ROS 2 Bridge fails to load, verify that your `LD_LIBRARY_PATH` includes the paths to your ROS 2 distribution (e.g., `/opt/ros/humble/lib`).
