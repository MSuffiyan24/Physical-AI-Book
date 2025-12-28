import numpy as np

def solve_hierarchical_wbc(J_balance, v_balance, J_reach, v_reach):
    """
    Conceptual Hierarchical WBC Solver using Null-Space Projection.
    Task 1 (Priority 1): Balance
    Task 2 (Priority 2): Reach
    """
    
    # 1. Solve for Task 1 (Balance)
    # q_dot = J_balance_pinv * v_balance
    J_balance_pinv = np.linalg.pinv(J_balance)
    q_dot_1 = J_balance_pinv @ v_balance
    
    # 2. Compute Null-Space Projector for Task 1
    # N1 = I - (J_balance_pinv * J_balance)
    I = np.eye(J_balance.shape[1])
    N1 = I - J_balance_pinv @ J_balance
    
    # 3. Solve for Task 2 (Reach) in the null-space of Task 1
    # q_dot = q_dot_1 + (J_reach * N1)_pinv * (v_reach - J_reach * q_dot_1)
    J_reach_projected = J_reach @ N1
    q_dot_2 = np.linalg.pinv(J_reach_projected) @ (v_reach - J_reach @ q_dot_1)
    
    q_dot_total = q_dot_1 + q_dot_2
    
    return q_dot_total

def run_wbc_lab():
    print("WBC Lab: Solving for Balance (Priority 1) and Reach (Priority 2)")
    
    # Dummy Jacobians for a 10-DOF humanoid (e.g., 6-DOF base + 4-DOF arm)
    J_balance = np.random.rand(3, 10) # 3D CoM task
    v_balance = np.array([0.0, 0.0, 0.0]) # Stay centered
    
    J_reach = np.random.rand(3, 10)   # 3D Hand task
    v_reach = np.array([0.1, 0.5, 0.0]) # Move hand forward and up
    
    q_dot = solve_hierarchical_wbc(J_balance, v_balance, J_reach, v_reach)
    
    print(f"Computed joint velocities: {q_dot.flatten()[:5]}...")
    print("Verification: J_balance @ q_dot =", np.allclose(J_balance @ q_dot, v_balance))

if __name__ == "__main__":
    run_wbc_lab()
