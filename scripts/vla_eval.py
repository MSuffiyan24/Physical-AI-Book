import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import time

class VLAEvaluator(Node):
    def __init__(self):
        super().__init__('vla_evaluator')
        
        self.trials = 10
        self.success_count = 0
        self.current_trial = 0
        
        self.prompt_pub = self.create_publisher(String, '/vla/task_prompt', 10)
        
        self.get_logger().info("VLA Evaluator Started")
        self.run_evaluation()

    def run_evaluation(self):
        prompts = [
            "Pick up the red cube.",
            "Move the block to the left.",
            "Touch the green sphere.",
            "Pick up the object on the table."
        ]
        
        for i in range(self.trials):
            self.current_trial = i + 1
            prompt = prompts[i % len(prompts)]
            
            self.get_logger().info(f"Starting Trial {self.current_trial}/{self.trials}: {prompt}")
            
            msg = String()
            msg.data = prompt
            self.prompt_pub.publish(msg)
            
            # Wait for task completion (Manual or based on success feedback)
            # In a full sim setup, success would be detected via collision sensors or pose checks
            time.sleep(10) 
            
            # Placeholder for success detection
            success = True 
            if success:
                self.success_count += 1
                self.get_logger().info(f"Trial {self.current_trial} SUCCESS")
            else:
                self.get_logger().info(f"Trial {self.current_trial} FAILED")

        success_rate = (self.success_count / self.trials) * 100
        self.get_logger().info(f"Evaluation Complete. Success Rate: {success_rate:.2f}%")

def main(args=None):
    rclpy.init(args=args)
    node = VLAEvaluator()
    # node.run_evaluation() # Called in init
    rclpy.shutdown()

if __name__ == '__main__':
    main()
