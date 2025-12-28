import pinocchio as pin
import numpy as np
import time

def run_ik_lab():
    # 1. Load a sample 7-DOF arm (e.g., from a URDF)
    # Note: Replace with actual URDF path in practice
    model = pin.buildSampleArm() 
    data = model.createData()
    
    # 2. Define the target end-effector pose
    # Let's move the hand to [0.5, 0.1, 0.4]
    oMdes = pin.SE3(np.eye(3), np.array([0.5, 0.1, 0.4]))
    JOINT_ID = model.getFrameId("effector") if "effector" in model.names else (model.njoints - 1)
    
    # 3. Initial guess
    q = pin.neutral(model)
    
    # 4. Parameters
    eps = 1e-4
    IT_MAX = 1000
    DT = 1e-1
    damp = 1e-6
    
    i = 0
    while True:
        pin.forwardKinematics(model, data, q)
        dMi = oMdes.actInv(data.oMi[JOINT_ID])
        err = pin.log(dMi).vector
        
        if np.linalg.norm(err) < eps:
            success = True
            break
        if i >= IT_MAX:
            success = False
            break
            
        J = pin.computeJointJacobian(model, data, q, JOINT_ID)
        v = np.linalg.solve(J.T @ J + damp * np.eye(model.nv), J.T @ err)
        q = pin.integrate(model, q, v * DT)
        
        if not i % 10:
            print(f"Iteration {i}: error = {np.linalg.norm(err):.6f}")
        i += 1

    if success:
        print(f"Convergence reached in {i} iterations")
        print(f"Final joint configuration: {q.flatten()}")
    else:
        print("Convergence failed")

if __name__ == "__main__":
    run_ik_lab()
