import numpy as np
import matplotlib.pyplot as plt

def generate_lipm_trajectory(x0, v0, zmp, zc, T, dt=0.01):
    """
    Generates a CoM trajectory using the LIPM closed-form solution.
    x(t) = (x0 - zmp) * cosh(w*t) + (v0/w) * sinh(w*t) + zmp
    """
    g = 9.81
    w = np.sqrt(g / zc)
    
    t = np.arange(0, T, dt)
    x = (x0 - zmp) * np.cosh(w * t) + (v0 / w) * np.sinh(w * t) + zmp
    v = (x0 - zmp) * w * np.sinh(w * t) + v0 * np.cosh(w * t)
    
    return t, x, v

def run_walking_lab():
    zc = 0.8  # CoM height
    T = 0.5   # Step duration
    
    # Start at x=0, velocity=0.5, ZMP is at 0.1 (step target)
    t, x, v = generate_lipm_trajectory(0.0, 0.5, 0.1, zc, T)
    
    print(f"Walking Lab: CoM moved from {x[0]:.2f} to {x[-1]:.2f} in {T}s")
    
    # Optional: Plotting if environment supports it
    # plt.plot(t, x)
    # plt.title("LIPM CoM Trajectory")
    # plt.show()

if __name__ == "__main__":
    run_walking_lab()
