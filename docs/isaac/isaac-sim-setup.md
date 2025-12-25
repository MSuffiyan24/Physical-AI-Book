---
sidebar_position: 4
title: GPU & Isaac Sim Setup
---

# GPU and Isaac Sim Setup Guide

This guide walks you through the complete workstation setup required to run NVIDIA Isaac Sim for the Physical AI and Humanoid Robotics course. We target **Ubuntu 22.04 LTS** as the reference operating system and use **Docker** for containerized simulation.

## 1. Hardware Requirements

Before starting, ensure your workstation meets the minimum GPU requirements. Isaac Sim requires an NVIDIA GPU with **Turing** architecture or newer.

| Component | Minimum Requirement | Recommended |
| :--- | :--- | :--- |
| **GPU** | RTX 20-series (Turing) | RTX 30/40-series (Ampere/Ada) |
| **VRAM** | 8 GB | 16 GB+ |
| **RAM** | 32 GB | 64 GB |
| **Storage** | 100 GB SSD | 500 GB NVMe |

To identify your GPU architecture, run:
```bash
lspci | grep -i nvidia
```

## 2. NVIDIA Driver Installation

Proper proprietary drivers are required for hardware acceleration. We recommend version **535** or later.

1.  **Remove existing drivers (optional but recommended for clean install)**:
    ```bash
    sudo apt-get purge nvidia*
    ```
2.  **Add the graphics drivers repository**:
    ```bash
    sudo add-apt-repository ppa:graphics-drivers/ppa
    sudo apt-get update
    ```
3.  **Install the recommended driver**:
    ```bash
    sudo ubuntu-drivers install
    ```
    *Alternatively, install a specific version*: `sudo apt install nvidia-driver-535`
4.  **Reboot your system**:
    ```bash
    sudo reboot
    ```
5.  **Verify the installation**:
    ```bash
    nvidia-smi
    ```
    Ensure the "Driver Version" is 535.x or higher.

## 3. Docker and NVIDIA Container Toolkit

Isaac Sim runs inside a Docker container. You must configure Docker to "see" your GPU.

### A. Install Docker Engine
Follow the official [Docker Ubuntu installation guide](https://docs.docker.com/engine/install/ubuntu/). After installation, add your user to the docker group:
```bash
sudo usermod -aG docker $USER
newgrp docker
```

### B. Install NVIDIA Container Toolkit
1.  **Configure the repository**:
    ```bash
    curl -fsSL https://nvidia.github.io/libnvidia-container/gpgkey | sudo gpg --dearmor -o /usr/share/keyrings/nvidia-container-toolkit-keyring.gpg \
      && curl -s -L https://nvidia.github.io/libnvidia-container/stable/deb/nvidia-container-toolkit.list | \
        sed 's#deb https://#deb [signed-by=/usr/share/keyrings/nvidia-container-toolkit-keyring.gpg] https://#g' | \
        sudo tee /usr/local/share/keyrings/nvidia-container-toolkit.list
    ```
2.  **Install the toolkit**:
    ```bash
    sudo apt-get update
    sudo apt-get install -y nvidia-container-toolkit
    ```
3.  **Restart Docker**:
    ```bash
    sudo systemctl restart docker
    ```
4.  **Verify GPU in Docker**:
    ```bash
    docker run --rm --runtime=nvidia --gpus all nvidia/cuda:12.2.0-base-ubuntu22.04 nvidia-smi
    ```

## 4. Isaac Sim Container Deployment

We use the official NVIDIA NGC container image for consistent simulator performance.

### A. NGC Credentials
1.  Generate an API Key at [NGC Setup](https://org.ngc.nvidia.com/setup/api-key).
2.  Log in to the registry:
    ```bash
    docker login nvcr.io
    ```
    *Username*: `$oauthtoken`  
    *Password*: [Your API Key]

### B. Pull the Image
```bash
docker pull nvcr.io/nvidia/isaac-sim:4.2.0
```
*Note: This image is ~10GB. Ensure you have a stable network connection.*

## 5. Launch Configuration

To render the simulator GUI from a container, you must allow local X11 connections.

### A. Host GUI Permission
On your host workstation, run:
```bash
xhost +local:docker
```

### B. Launch Script
Save the following as `launch_isaac.sh` and run it:
```bash
docker run --name isaac-sim --entrypoint bash -it --runtime=nvidia --gpus all \
  -e "ACCEPT_EULA=Y" \
  -e "PRIVACY_CONSENT=Y" \
  --network host \
  -e DISPLAY=$DISPLAY \
  -v /tmp/.X11-unix:/tmp/.X11-unix \
  -v ~/docker/isaac-sim/cache/kit:/root/.cache/nvidia/kit \
  -v ~/docker/isaac-sim/cache/ov:/root/.cache/ov \
  -v ~/docker/isaac-sim/data:/root/.local/share/ov/data \
  -v ~/docker/isaac-sim/documents:/root/Documents \
  nvcr.io/nvidia/isaac-sim:4.2.0
```
Inside the container, start the simulator:
```bash
./runheadless.native.sh
```
*Wait for the GUI to initialize on your host display.*

## 6. Verification

Ensure your environment is performant and stable.

### A. GPU Check
In the Isaac Sim viewport, navigate to **Window -> Console**. Look for the following log entry:
> `[RTX Real-time] GPU detected: [Your GPU Name]`

If you see `[Software Renderer]`, hardware acceleration is NOT working.

### B. Physics Sanity Check
1.  Navigate to **Create -> Physics -> Simple Room**.
2.  Press **Play** (Spacebar) on the left toolbar.
3.  Ensure the "Hello World" cube interacts with gravity correctly.

## 7. Troubleshooting

| Error | Cause | Solution |
| :--- | :--- | :--- |
| `X11 connection refused` | Missing host GUI permissions | Run `xhost +local:docker` on the host. |
| `GPU driver mismatch` | Container CUDA version vs Host | Ensure Host Driver >= 535. |
| `OutOfMemory (VRAM)` | Too many apps using GPU | Close Chrome/Other GPU apps before launching. |
| `Failed to load KIT` | Corrupt cache | Delete `~/docker/isaac-sim/cache` and restart. |







