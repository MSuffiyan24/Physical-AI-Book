# Quickstart: Humanoid Robotics Environment

**Feature**: 009-humanoid-robotics-content

## Environment Verification

1. **Verify Pinocchio Install**:
   ```bash
   python3 -c "import pinocchio; print('Pinocchio version:', pinocchio.__version__)"
   ```

2. **Kinematic Test (RViz)**:
   ```bash
   ros2 launch physical_ai_humanoids rviz_view.launch.py model:=unitree_h1
   ```
   *Expectation*: RViz opens with the H1 humanoid. Moving joint sliders updates the 3D model.

3. **Balance Test (Isaac Sim)**:
   - Open Isaac Sim.
   - Run the provided script: `python3 labs/humanoid_balance.py`
   - *Expectation*: The robot spawns and maintains a steady stance.

## Lab 1: Forward Kinematics

Create a script `fk_check.py`:
```python
import pinocchio as pin
import numpy as np

model = pin.buildModelFromUrdf("h1.urdf")
data = model.createData()
q = pin.neutral(model)

pin.forwardKinematics(model, data, q)
print("Base link pose:", data.oMi[1])
```
Run this to verify your model loading.
