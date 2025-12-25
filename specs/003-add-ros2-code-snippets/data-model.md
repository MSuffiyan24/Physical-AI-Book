# Data Model (Technical Content Structure)

This document defines the schema for ROS 2 code snippets and the directory structure for example packages.

## ROS 2 Package Structure (`physical_ai_examples`)

Students should be able to clone or replicate this structure:

```text
physical_ai_examples/
├── package.xml             # Metadata and dependencies
├── setup.py                # Build script for Python
├── setup.cfg               # Entry point configuration
├── resource/
│   └── physical_ai_examples # Marker for colcon
├── test/
│   ├── test_copyright.py
│   ├── test_flake8.py
│   └── test_pep257.py
└── physical_ai_examples/
    ├── __init__.py
    ├── minimal_publisher.py # Example Story 1
    ├── minimal_subscriber.py# Example Story 1
    └── vla_planner.py       # Example Story 3
```

## Code Snippet Schema (MDX)

Snippets in the documentation MUST follow this format:

```markdown
### Example: [Short Title]

[Brief description of the logic]

```python title="minimal_publisher.py"
import rclpy
# ... code ...
```

- **Annotations**: Use `#` for Python comments to explain specific ROS 2 decorators.
```
