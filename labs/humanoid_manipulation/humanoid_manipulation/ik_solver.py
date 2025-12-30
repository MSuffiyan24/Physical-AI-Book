import pinocchio as pin
import numpy as np

class IKSolver:
    def __init__(self, urdf_path):
        """
        Initialize the IK solver with a URDF.
        """
        self.model = pin.buildModelFromUrdf(urdf_path)
        self.data = self.model.createData()
        self.joint_names = [name for name in self.model.names if name != 'universe']
        
    def solve_ik(self, target_pose, joint_id, q_guess=None):
        """
        Solve IK for a given joint to reach a target pose.
        target_pose: pin.SE3
        joint_id: ID of the joint to move
        """
        if q_guess is None:
            q_guess = pin.neutral(self.model)
            
        # Numerical IK parameters
        eps = 1e-4
        IT_MAX = 1000
        DT = 1e-1
        damp = 1e-6
        
        q = q_guess.copy()
        for i in range(IT_MAX):
            pin.forwardKinematics(self.model, self.data, q)
            dMi = target_pose.actInv(self.data.oMi[joint_id])
            err = pin.log(dMi).vector
            if np.linalg.norm(err) < eps:
                return q, True
            
            J = pin.computeJointJacobian(self.model, self.data, q, joint_id)
            v = -J.T.dot(np.linalg.solve(J.dot(J.T) + damp * np.eye(6), err))
            q = pin.integrate(self.model, q, v * DT)
            
        return q, False

if __name__ == "__main__":
    # Example usage:
    # solver = IKSolver("path/to/h1.urdf")
    pass
