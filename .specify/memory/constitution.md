# Physical AI Book Constitution

## Core Principles

### I. CLI Interface
Every technical component (scripts, nodes, utilities) must be accessible via CLI. Logging must be clear and structured to ensure debuggability in headless environments (e.g., Docker, remote servers).

### II. Test-First (Simulated-First)
Robotic logic must be verifiable in simulation (Isaac Sim/Gazebo) before being considered complete. Success criteria must include measurable metrics like latency and task completion rates.

### III. Accessibility & Simplicity
Technical implementations must prioritize accessibility. Use quantization (4-bit/8-bit) and "Lite" models to ensure software runs on consumer-grade hardware. Documentation must be modular and follow the "tutorial-first" approach.

### IV. Integration Testing
New features must include integration guides for ROS 2 and simulator bridges. Cross-module dependencies must be explicitly documented.

## Performance Standards
- **Inference Latency**: Real-time control nodes should aim for < 800ms latency.
- **Documentation**: All code snippets in docs must be runnable.

## Governance
This constitution supersedes individual feature plans. All implementations must adhere to these principles to maintain project quality and accessibility.

**Version**: 1.0.0 | **Ratified**: 2025-12-28 | **Last Amended**: 2025-12-28