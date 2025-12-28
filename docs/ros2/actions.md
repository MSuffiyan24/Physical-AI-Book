---
sidebar_position: 3
title: Actions
---

# ROS 2 Actions

Actions are one of the communication types in ROS 2 and are intended for long running tasks. They consist of three parts: a goal, feedback, and a result.

## Action Concepts

Actions are built on top of topics and services. Their functionality is similar to services, except actions can be canceled. They also provide steady feedback, as opposed to services which return a single response.

An action uses a client-server model, similar to the publisher-subscriber model (described in the Topics tutorial). An "Action Client" node sends a goal to an "Action Server" node that acknowledges the goal and returns a stream of feedback and a result.

### The Goal-Feedback-Result Cycle

1.  **Goal**: The client sends a goal to the server.
2.  **Feedback**: The server provides periodic updates to the client.
3.  **Result**: The server sends the final result to the client.

## CLI Tools

You can interact with actions using the command line:

```bash
ros2 action list
ros2 action info /fibonacci
ros2 action send_goal /fibonacci example_interfaces/action/Fibonacci "{order: 5}"
```

## Python Example

We have provided a simple Action Server and Client example in the `physical_ai_examples` package.

### Source Code

- **Server**: `physical_ai_examples/simple_action_server.py`
- **Client**: `physical_ai_examples/simple_action_client.py`

### Running the Example

1.  Start the Action Server:
    ```bash
    ros2 run physical_ai_examples simple_action_server
    ```

2.  In a new terminal, start the Action Client:
    ```bash
    ros2 run physical_ai_examples simple_action_client
    ```

You should see the Fibonacci sequence being generated and printed as feedback, followed by the final result.
