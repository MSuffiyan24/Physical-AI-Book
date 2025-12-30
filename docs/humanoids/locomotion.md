---
sidebar_position: 2
title: Locomotion  
---

# Locomotion

This section details the mechanics and control algorithms for humanoid robot locomotion.

## Key Concepts

- Bipedal Walking
- ZMP (Zero Moment Point)
- Dynamic Stability

## Hands-on Lab: ZMP Stability in Isaac Sim

**Goal**: Verify the Zero Moment Point (ZMP) stability criterion for a bipedal robot walking in a simulated environment.

### Prerequisites

- [ ] NVIDIA Isaac Sim 2023.1.1+
- [ ] Python 3.10+ environment with `isaacsim` package installed
- [ ] Basic understanding of Python scripting

### Steps

1.  **Launch Isaac Sim** and load the simple biped robot USD asset.
2.  **Create a ZMP Calculation Script**:
    Create a file named `calc_zmp.py` with the following logic:

    ```python
    import numpy as np

    def calculate_zmp(force_sensors, robot_mass, com_pos):
        """
        Calculate ZMP from force sensor data.
        
        Args:
            force_sensors (list): List of force sensor readings (left_foot, right_foot).
            robot_mass (float): Mass of the robot in kg.
            com_pos (np.array): Center of Mass position [x, y, z].
        
        Returns:
            np.array: ZMP position [x, y, 0].
        """
        # ZMP calculation using ground reaction forces
        total_force = sum([f.force[2] for f in force_sensors])
        if total_force == 0:
            return np.array([0, 0, 0])
            
        # Formula: ZMP_x = (sum(x_i * f_z_i) - sum(z_i * f_x_i)) / sum(f_z_i)
        # Note: z_i is assumed to be 0 for contact points on the ground plane.
        zmp_x = (force_sensors[0].pos[0] * force_sensors[0].force[2] + 
                 force_sensors[1].pos[0] * force_sensors[1].force[2]) / total_force
                 
        zmp_y = (force_sensors[0].pos[1] * force_sensors[0].force[2] + 
                 force_sensors[1].pos[1] * force_sensors[1].force[2]) / total_force
                 
        return np.array([zmp_x, zmp_y, 0])
    
    # Test with dummy data
    class MockSensor:
        def __init__(self, pos, force):
            self.pos = pos
            self.force = force

    left_foot = MockSensor(pos=[0.1, 0.2, 0], force=[0, 0, 500])
    right_foot = MockSensor(pos=[0.1, -0.2, 0], force=[0, 0, 500])
    
    zmp = calculate_zmp([left_foot, right_foot], 50, [0.1, 0, 1.0])
    print(f"Calculated ZMP: {zmp}")
    ```

3.  **Run the Simulation**: Execute the walking controller script and log the ZMP data.
4.  **Visualize**: Use the Isaac Sim visualizer to plot the ZMP trajectory relative to the support polygon (footprint).

### Expected Outcome

- The calculated ZMP (green dot) should remain strictly within the convex hull of the robot's support polygon (the feet on the ground) throughout the walking cycle.
- If the ZMP exits the support polygon, the robot should be observed tipping over in the simulation.