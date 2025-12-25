# Feature Specification: Code snippets and ROS 2 packages for Physical AI course

**Feature Branch**: `003-add-ros2-code-snippets`  
**Created**: 2025-12-25  
**Status**: Draft  
**Input**: User description: "Code snippets and ROS 2 packages for Physical AI course"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Run ROS 2 Node Examples (Priority: P1)

As a student, I want to see clear, highlighted code snippets for ROS 2 nodes so that I can understand how to implement basic publishers and subscribers.

**Why this priority**: Core learning objective; seeing the code is the first step to understanding the implementation details of ROS 2.

**Independent Test**: Verify that the "ROS2 > Nodes Topics Services" page contains syntax-highlighted code blocks for both Publisher and Subscriber nodes.

**Acceptance Scenarios**:

1. **Given** I am on the "Nodes, Topics, and Services" page, **When** I scroll to the examples, **Then** I see formatted code blocks for a Minimal Publisher.
2. **Given** a code block, **When** I look at the syntax, **Then** I see proper highlighting for Python keywords and ROS 2 specific imports.

---

### User Story 2 - Use ROS 2 Package Boilerplate (Priority: P2)

As a student, I want to access a standardized ROS 2 package structure so that I don't have to manually create `package.xml` and `setup.py` files every time.

**Why this priority**: Reduces friction for students; allows them to focus on the AI/Robotics logic rather than configuration overhead.

**Independent Test**: Verify the existence of a "Packages" section or a link to a template repository/directory containing a valid ROS 2 package structure.

**Acceptance Scenarios**:

1. **Given** I am in the "ROS 2 Overview" section, **When** I look for templates, **Then** I find instructions or a link to a `physical_ai_pkg` boilerplate.
2. **Given** the boilerplate files, **When** I run `colcon build`, **Then** the package compiles without errors.

---

### User Story 3 - Implement Advanced VLA Logic (Priority: P3)

As a curriculum developer, I want to provide complex code snippets for VLA (Vision-Language-Action) integration so that students can see how LLMs interface with robot controllers.

**Why this priority**: Demonstrates high-level integration; differentiates this course from basic robotics courses.

**Independent Test**: Verify that the "VLA > LLM Planning" page includes a code snippet showing a pseudo-code or actual Python implementation of an LLM prompt-to-action mapper.

**Acceptance Scenarios**:

1. **Given** I am on the "LLM Planning" page, **When** I view the "Integration" section, **Then** I see a code example using a mock LLM client to generate a robot plan.

### Edge Cases

- **Version Incompatibility**: ROS 2 Humble vs Iron. Code snippets MUST specify the targeted ROS 2 distribution.
- **Copy-Paste Errors**: Long code blocks might be truncated or misformatted. A "Copy to Clipboard" button is essential.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST render syntax-highlighted code blocks for Python, C++, and YAML.
- **FR-002**: Each code block SHOULD include a "Copy" button for easy extraction.
- **FR-003**: The documentation MUST include a section for "Sample ROS 2 Packages" containing links to downloadable source code or clear instructions on directory structure.
- **FR-004**: Code snippets MUST include inline comments explaining ROS 2 specific decorators and methods (e.g., `@node`, `create_publisher`).
- **FR-005**: All code examples MUST be tested against the recommended ROS 2 distribution (Humble).

### Key Entities

- **Code Snippet**: An MDX component for displaying code with highlighting and copy features.
- **ROS 2 Package**: A collection of files (src, include, package.xml, etc.) representing a functional unit of robotics software.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of code snippets in the "ROS2" and "VLA" sections are syntax-highlighted.
- **SC-002**: A functional "Copy to Clipboard" button is present on all code blocks larger than 5 lines.
- **SC-003**: At least one complete "Example Package" is available for download or cloning, containing a valid `package.xml`.
- **SC-004**: Build instructions for the example packages return a "Build Finished" status in under 2 minutes on standard hardware.