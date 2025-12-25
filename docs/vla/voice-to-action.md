---
sidebar_position: 3
title: Voice to Action
---

# Voice to Action

Translating spoken commands into robot execution.

## Pipeline

- Speech-to-Text (Whisper)
- Intent Recognition
- Action Execution

## Hands-on Lab: Building a Voice Command Pipeline

**Goal**: Implement a basic pipeline that converts spoken text commands into executable robot intent.

### Prerequisites

- [ ] Python 3.8+
- [ ] `openai-whisper` library (optional, mock provided)
- [ ] Basic NLP understanding

### Steps

1.  **Define the Intent Dictionary**: Map distinct phrases to robot function calls.
2.  **Create the Intent Matcher**:
    Write a script `voice_pipeline.py` to process text input:

    ```python
    import re

    # Mock Robot Interface
    class Robot:
        def move_forward(self):
            print("ACTUATOR: Moving Forward")
        def stop(self):
            print("ACTUATOR: Stopping")
        def pick_up(self, object_name):
            print(f"ACTUATOR: Picking up {object_name}")

    robot = Robot()

    def process_command(text_command):
        """
        Convert text to robot action.
        """
        text = text_command.lower()
        
        if "move forward" in text or "go ahead" in text:
            return robot.move_forward()
        elif "stop" in text or "halt" in text:
            return robot.stop()
        elif "pick up" in text:
            # Simple extraction
            match = re.search(r"pick up (?:the )?(\w+)", text)
            if match:
                obj = match.group(1)
                return robot.pick_up(obj)
        
        print(f"UNKNOWN COMMAND: {text}")

    # Simulation Loop
    commands = [
        "Robot, move forward",
        "Please pick up the apple",
        "Stop now!",
        "Dance for me"
    ]

    for cmd in commands:
        print(f"User: {cmd}")
        process_command(cmd)
        print("-" * 20)
    ```

3.  **Run the Pipeline**: Execute the script to verify intent mapping.
4.  **(Optional) Connect Whisper**: Replace the hardcoded `commands` list with input from `whisper.transcribe()`.

### Expected Outcome

- The script should correctly identify "move forward", "stop", and "pick up" commands.
- The output should verify the correct "ACTUATOR" function call for each known command.
- Unknown commands (e.g., "Dance") should be flagged as UNKNOWN.