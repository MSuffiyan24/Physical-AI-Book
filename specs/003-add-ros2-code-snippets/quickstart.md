# Quickstart: Verifying Technical Content

## Prerequisites

- Node.js (v18+)
- ROS 2 Humble (installed locally or via Docker)
- Python 3.10+

## Verification Steps

1.  **Docusaurus Preview**:
    ```bash
    npm start
    ```
    Navigate to **ROS2 > Nodes Topics Services** and ensure the Publisher/Subscriber code blocks render with highlighting and a "Copy" button.

2.  **ROS 2 Package Build**:
    ```bash
    # Assuming ROS 2 environment is sourced
    mkdir -p ~/ros2_ws/src
    cp -r ./docs/ros2/physical_ai_examples ~/ros2_ws/src/
    cd ~/ros2_ws
    colcon build --packages-select physical_ai_examples
    ```
    Verify output: `Finished <<< physical_ai_examples [X.Xs]`.

3.  **Run Example Node**:
    ```bash
    source install/setup.bash
    ros2 run physical_ai_examples minimal_publisher
    ```
