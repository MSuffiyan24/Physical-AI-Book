---
sidebar_position: 3
title: Humanoid Import
---

# Humanoid URDF to USD Workflow

Importing a humanoid robot into Isaac Sim requires converting the standard URDF format into NVIDIA's **USD (Universal Scene Description)** format and configuring the physics properties.

## 1. Importing the URDF

1.  **Preparation**: Ensure your humanoid URDF and all associated meshes (STL/OBJ) are in a single directory. Use relative paths in the URDF.
2.  **Open Importer**: In Isaac Sim, go to `Isaac Utils` -> `Workflows` -> `URDF Importer`.
3.  **Importer Settings**:
    -   **Input File**: Path to your `.urdf` or `.xacro`.
    -   **Import Config**:
        -   Toggle **Fix Base** (usually OFF for mobile humanoids).
        -   Toggle **Create Physics Product** (ON).
        -   Toggle **Self Collision** (ON).
    -   Click **Import**.

## 2. Articulation Body Configuration

After import, your robot appears as a set of nested Prims. The top-level Prim must have an **Articulation Body** component.

### Joint Drives & PD Control
For a humanoid to move, each joint needs a "Drive".
1.  Navigate to a joint Prim in the Stage window.
2.  In the Properties panel, locate the **Drive** section.
3.  Set the **Type** to `Angular` or `Linear`.
4.  Configure **Stiffness** (P-gain) and **Damping** (D-gain).
    -   Example for a knee joint: `Stiffness: 10000`, `Damping: 1000`.

### Verifying Physics
Press the **Play** button in Isaac Sim. If the humanoid collapses or explodes, check your damping/stiffness values and collision geometry.

## 3. Saving as USD
Once configured, save the stage as a `.usd` file. This file can now be referenced in Python scripts or Omniverse Replicator scenarios.
