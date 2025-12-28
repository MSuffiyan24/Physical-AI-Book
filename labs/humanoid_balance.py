import numpy as np
import time

class SimpleHumanoidBalance:
    def __init__(self, com_height=0.8):
        self.com_height = com_height
        self.g = 9.81
        
        # Current state: [x, dx, ddx]
        self.state_x = np.array([0.0, 0.0, 0.0])
        self.state_y = np.array([0.0, 0.0, 0.0])
        
        # Support polygon (feet coordinates)
        # Assuming feet are at +/- 0.1 on Y axis
        self.support_min_y = -0.15
        self.support_max_y = 0.15
        self.support_min_x = -0.1
        self.support_max_x = 0.1

    def calculate_zmp(self, state):
        pos, vel, acc = state
        return pos - (self.com_height / self.g) * acc

    def apply_push(self, force_x, force_y, duration=0.1):
        # Simplistic impulsive force update
        self.state_x[1] += force_x * duration
        self.state_y[1] += force_y * duration
        print(f"Push applied! New velocity: X={self.state_x[1]:.2f}, Y={self.state_y[1]:.2f}")

    def update(self, dt):
        # Update positions using basic Euler integration
        self.state_x[0] += self.state_x[1] * dt
        self.state_y[0] += self.state_y[1] * dt
        
        # Simplistic PD control to return to center
        kp = 10.0
        kd = 5.0
        self.state_x[2] = -kp * self.state_x[0] - kd * self.state_x[1]
        self.state_y[2] = -kp * self.state_y[0] - kd * self.state_y[1]
        
        # Integrate velocity
        self.state_x[1] += self.state_x[2] * dt
        self.state_y[1] += self.state_y[2] * dt

    def run_simulation(self, steps=100):
        dt = 0.01
        for i in range(steps):
            self.update(dt)
            zmp_x = self.calculate_zmp(self.state_x)
            zmp_y = self.calculate_zmp(self.state_y)
            
            stable_x = self.support_min_x <= zmp_x <= self.support_max_x
            stable_y = self.support_min_y <= zmp_y <= self.support_max_y
            
            if i == 20:
                self.apply_push(2.0, 0.5)
                
            if not (stable_x and stable_y):
                print(f"Step {i}: UNSTABLE! ZMP=({zmp_x:.2f}, {zmp_y:.2f})")
            elif i % 10 == 0:
                print(f"Step {i}: Stable. CoM=({self.state_x[0]:.2f}, {self.state_y[0]:.2f})")
            
            time.sleep(0.01)

if __name__ == "__main__":
    sim = SimpleHumanoidBalance()
    sim.run_simulation()
