class GraspManager:
    def __init__(self):
        self.state = "OPEN"
        
    def get_joint_targets(self, command):
        """
        Maps Int8 commands to joint targets for the 3-finger hand.
        0: OPEN, 1: CLOSE (POWER), 2: PINCH
        """
        if command == 0:
            self.state = "OPEN"
            return [0.0, 0.0, 0.0] # Fully open
        elif command == 1:
            self.state = "CLOSED"
            return [1.0, 1.0, 1.0] # Fully closed
        elif command == 2:
            self.state = "PINCH"
            return [0.8, 0.8, 0.0] # Index and Thumb closed
        return [0.0, 0.0, 0.0]
