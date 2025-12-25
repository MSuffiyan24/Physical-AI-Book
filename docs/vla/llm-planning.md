---
sidebar_position: 1
title: LLM Planning
---

# LLM Planning

Using Large Language Models for high-level robot task planning.

## Approaches

- Chain of Thought
- Code Generation for Control

## Integration Example: VLA Planner

The following example demonstrates how a ROS 2 node can interface with an LLM to generate robot plans from natural language commands.

### VLA Planner Node

This node subscribes to a `voice_command` topic and publishes a structured JSON plan to `robot_plan`.

```python title="vla_planner.py"
import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import json

class VLAPlanner(Node):
    def __init__(self):
        super().__init__('vla_planner')
        self.publisher_ = self.create_publisher(String, 'robot_plan', 10)
        self.subscription = self.create_subscription(
            String, 'voice_command', self.voice_callback, 10)

    def voice_callback(self, msg):
        # In a real scenario, this would call an LLM API (OpenAI, Anthropic, etc.)
        plan = self.generate_llm_plan(msg.data)
        
        plan_msg = String()
        plan_msg.data = json.dumps(plan)
        self.publisher_.publish(plan_msg)

    def generate_llm_plan(self, command):
        # Mock logic representing LLM output
        if "pick up" in command.lower():
            return {"action": "grasp", "target": "object"}
        return {"action": "wait"}

def main(args=None):
    rclpy.init(args=args)
    vla_planner = VLAPlanner()
    rclpy.spin(vla_planner)
```