# Data Model (Guide Structure)

The setup guide is structured as a sequential flow of "Check -> Install -> Verify".

## Guide Hierarchy

1.  **Hardware Requirements**: Table of supported GPU architectures (Pascal, Turing, Ampere, Ada Lovelace).
2.  **Host Setup**:
    -   NVIDIA Driver Installation.
    -   Docker Engine Installation.
    -   NVIDIA Container Toolkit Setup.
3.  **Isaac Sim Deployment**:
    -   NVIDIA NGC Account setup (Prerequisite for pulling).
    -   Docker Pull command.
    -   Launch Script explanation.
4.  **Verification**:
    -   GPU Acceleration check inside container.
    -   Physics engine sanity check.
5.  **Troubleshooting**:
    -   Common error codes and resolutions.
