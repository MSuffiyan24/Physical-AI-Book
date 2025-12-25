# Research: GPU and Isaac Sim setup guide

**Decision**: Target Ubuntu 22.04 LTS as the primary host OS and use Docker for Isaac Sim execution.
**Rationale**: NVIDIA Isaac Sim has the best compatibility and performance on Ubuntu 22.04. Docker isolation prevents host-level library conflicts and simplifies dependency management for students.
**Alternatives considered**: Native installation on Windows (WSL2). Rejected as the primary guide due to increased complexity in X11/GUI forwarding and potential performance overhead compared to native Linux.

## Key Decisions

1.  **Driver Version**: Recommend NVIDIA Driver 535 or later (Production Branch) for stability with Isaac Sim 4.x.
2.  **Container Toolkit**: Use the official `nvidia-container-toolkit` to enable GPU pass-through to Docker.
3.  **Image Source**: Use `nvcr.io/nvidia/isaac-sim:4.2.0` as the reference image.
4.  **GUI Forwarding**: Use the `--network host` and `DISPLAY` environment variable for local X11 socket sharing.

## Technical Findings

- **GPU Check**: `lspci | grep -i nvidia` is the standard for hardware identification.
- **Driver Install**: `sudo ubuntu-drivers install` is the safest method for students.
- **Docker Post-install**: Students MUST be added to the `docker` group to avoid using `sudo` for simulation tasks.
- **X11 Security**: `xhost +local:docker` is required on the host before launching the container to allow GUI rendering.

## Unresolved Questions (NEEDS CLARIFICATION)

*None.*
