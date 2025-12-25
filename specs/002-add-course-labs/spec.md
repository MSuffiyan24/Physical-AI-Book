# Feature Specification: Add hands-on labs and exercises

**Feature Branch**: `002-add-course-labs`
**Created**: 2025-12-25
**Status**: Draft
**Input**: User description: "Add hands-on labs and exercises to existing Physical AI & Humanoid Robotics course chapters"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Humanoid Robot Simulation Lab (Priority: P1)

As a student, I want to complete a simulation lab on humanoid locomotion so that I can apply the theoretical ZMP concepts in a safe environment.

**Why this priority**: "Humanoids" is a core pillar of the course, and simulation is the safest/most accessible way to learn.

**Independent Test**: Verify that the "Humanoids > Locomotion" page contains a "Hands-on Lab" section with a verifiable simulation exercise.

**Acceptance Scenarios**:

1. **Given** I am on the "Humanoids > Locomotion" page, **When** I scroll to the bottom, **Then** I see a "Hands-on Lab: ZMP Stability in Isaac Sim" section.
2. **Given** I am reading the lab instructions, **When** I follow the "Prerequisites" link, **Then** I am directed to the Isaac Sim setup page.
3. **Given** I complete the simulation steps, **When** I check the "Expected Output" section, **Then** I see a screenshot or video of the stable walking gait to compare against.

---

### User Story 2 - Voice-to-Action Integration Lab (Priority: P2)

As a student, I want to implement a basic voice command pipeline so I can understand how VLA (Vision-Language-Action) systems work.

**Why this priority**: VLA is a cutting-edge topic; practical experience with LLMs/Voice integration is highly valuable.

**Independent Test**: Verify that the "VLA > Voice to Action" page contains a lab guide for connecting a speech model to a robot command.

**Acceptance Scenarios**:

1. **Given** I am on the "VLA > Voice to Action" page, **When** I navigate to the "Exercises" section, **Then** I see a "Lab: Building a Voice Command Pipeline" guide.
2. **Given** I am looking at the code snippets in the lab, **When** I copy them, **Then** they form a complete, runnable Python script (mocking the robot hardware if needed).

---

### User Story 3 - ROS 2 Navigation Lab (Priority: P3)

As a student, I want to configure a Nav2 stack for a mobile base so I can learn about path planning and obstacle avoidance.

**Why this priority**: Fundamental skill for any mobile robotics work.

**Independent Test**: Verify the "Isaac > Nav2" page includes a configuration exercise.

**Acceptance Scenarios**:

1. **Given** I am on the "Isaac > Nav2" page, **When** I look for practical work, **Then** I find a "Lab: Configuring Nav2 for a Differential Drive Robot" section.
2. **Given** the lab instructions, **When** I review the "Challenge" section, **Then** I see a task to modify the planner parameters to handle a narrow corridor.

### Edge Cases

- **Missing Software**: Users might skip the setup phase. Labs MUST explicitly list all software prerequisites at the top.
- **Hardware unavailability**: Labs MUST provide simulation alternatives or mock interfaces so students without physical robots can still complete the logic portions.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The system MUST display a "Hands-on Lab" or "Exercises" section at the end of the following content pages:
    - `docs/humanoids/locomotion.md`
    - `docs/vla/voice-to-action.md`
    - `docs/isaac/nav2.md`
- **FR-002**: Each lab section MUST include:
    - **Goal**: One sentence explaining the learning objective.
    - **Prerequisites**: Bulleted list of required software/hardware.
    - **Steps**: Numbered list of actions to perform.
    - **Expected Outcome**: Description or visual of the successful state.
- **FR-003**: The "Humanoids" lab MUST focus on ZMP (Zero Moment Point) stability verification in simulation.
- **FR-004**: The "VLA" lab MUST provide code snippets for a mock voice-to-action pipeline (e.g., Text-to-Intent mapping).
- **FR-005**: The "Nav2" lab MUST guide the user through generating a basic configuration file.

### Key Entities

- **Lab Section**: A structured content block within a Markdown document.
- **Prerequisite Link**: A reference to another documentation page (e.g., Setup or Hardware).

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 3 existing content pages are updated with a distinct Lab/Exercise section.
- **SC-002**: 100% of the added labs include "Goal", "Prerequisites", "Steps", and "Expected Outcome" subsections.
- **SC-003**: All code snippets provided in the labs are syntactically correct (for the specified language, e.g., Python/YAML).
- **SC-004**: Each lab links back to at least 1 prerequisite or setup page to ensure user readiness.