---
sidebar_position: 1
title: Nodes, Topics, Services
---

# Nodes, Topics, and Services

The fundamental building blocks of ROS 2.

## Concepts

- **Nodes**: Executable processes.
- **Topics**: Publish/Subscribe communication (Asynchronous, Many-to-Many).
- **Services**: Request/Reply communication (Synchronous/Asynchronous call, One-to-One).

## Topics (Publish/Subscribe)

Topics are used for streaming data. Publishers send data without knowing who receives it, and Subscribers receive data without knowing who sent it.

### Minimal Publisher

The following Python node publishes a "Hello World" message to the `topic` topic every 0.5 seconds.

```python title="minimal_publisher.py"
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class MinimalPublisher(Node):
    def __init__(self):
        # Initialize the node with the name 'minimal_publisher'
        super().__init__('minimal_publisher')
        # Create a publisher on the 'topic' topic with a queue size of 10
        self.publisher_ = self.create_publisher(String, 'topic', 10)
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.i = 0

    def timer_callback(self):
        msg = String()
        msg.data = 'Hello World: %d' % self.i
        self.publisher_.publish(msg)
        self.get_logger().info('Publishing: "%s"' % msg.data)
        self.i += 1

def main(args=None):
    rclpy.init(args=args)
    minimal_publisher = MinimalPublisher()
    rclpy.spin(minimal_publisher)
    minimal_publisher.destroy_node()
    rclpy.shutdown()
```

### Minimal Subscriber

This node listens to the `topic` topic and logs any incoming messages.

```python title="minimal_subscriber.py"
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class MinimalSubscriber(Node):
    def __init__(self):
        super().__init__('minimal_subscriber')
        # Create a subscription to the 'topic' topic
        self.subscription = self.create_subscription(
            String,
            'topic',
            self.listener_callback,
            10)

    def listener_callback(self, msg):
        self.get_logger().info('I heard: "%s"' % msg.data)

def main(args=None):
    rclpy.init(args=args)
    minimal_subscriber = MinimalSubscriber()
    rclpy.spin(minimal_subscriber)
    minimal_subscriber.destroy_node()
    rclpy.shutdown()
```

## Services (Request/Reply)

Services allow nodes to send a request and receive a response. Unlike topics, services are two-way synchronous or asynchronous calls.

### Synchronous vs Asynchronous

- **Synchronous**: The client blocks/waits until the server responds. This can freeze the node if the service takes too long.
- **Asynchronous**: The client sends the request and continues processing (e.g., via a callback or future). This is the recommended approach in ROS 2 `rclpy` to prevent deadlocks.

### Service Examples

We have provided a simple Service Server and Client example in the `physical_ai_examples` package.

#### Source Code

- **Server**: `physical_ai_examples/simple_service_server.py`
- **Client**: `physical_ai_examples/simple_service_client.py`

#### Running the Example

1.  Start the Service Server:
    ```bash
    ros2 run physical_ai_examples simple_service_server
    ```

2.  In a new terminal, call the service with two integers (e.g., 2 and 3):
    ```bash
    ros2 run physical_ai_examples simple_service_client 2 3
    ```

You should see the client log the result: `Result of add_two_ints: 2 + 3 = 5`.