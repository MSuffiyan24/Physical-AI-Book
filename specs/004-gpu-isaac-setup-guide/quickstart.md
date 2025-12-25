# Quickstart: Verifying the Setup

This guide provides a rapid checklist to confirm the environment is ready for the course.

## 1. Host GPU Check
Run:
```bash
nvidia-smi
```
**Success**: Driver version >= 535 and GPU is detected.

## 2. Container GPU Check
Run:
```bash
docker run --rm --runtime=nvidia --gpus all nvidia/cuda:12.2.0-base-ubuntu22.04 nvidia-smi
```
**Success**: GPU is detected *inside* the container.

## 3. Isaac Sim Launch
Execute the launch command provided in the guide.
**Success**: The Omniverse Kit splash screen appears, followed by the Isaac Sim viewport.
