# Tasks: Code snippets and ROS 2 packages

**Feature Branch**: `003-add-ros2-code-snippets`
**Spec**: [spec.md](spec.md)
**Plan**: [plan.md](plan.md)

## Phases

### Phase 1: Setup
**Goal**: Configure documentation environment for technical content.

- [x] T001 Verify `prism` configuration in `docusaurus.config.js` for `python`, `cpp`, and `bash` support
- [x] T002 Create directory structure for sample package in `docs/ros2/physical_ai_examples`

### Phase 2: Foundational
**Goal**: Establish the standard ROS 2 package boilerplate.

- [x] T003 [P] Create `docs/ros2/physical_ai_examples/package.xml` with Humble distribution boilerplate
- [x] T004 [P] Create `docs/ros2/physical_ai_examples/setup.py` and `setup.cfg` for Python node entry points
- [x] T005 [P] Create `docs/ros2/physical_ai_examples/resource/physical_ai_examples` empty marker file

### Phase 3: User Story 1 - Run ROS 2 Node Examples
**Goal**: Implement and document basic Node examples (P1).
**Independent Test**: Verify code blocks render correctly in `docs/ros2/nodes-topics-services.md`.

- [x] T006 [P] [US1] Implement `docs/ros2/physical_ai_examples/physical_ai_examples/minimal_publisher.py`
- [x] T007 [P] [US1] Implement `docs/ros2/physical_ai_examples/physical_ai_examples/minimal_subscriber.py`
- [x] T008 [US1] Update `docs/ros2/nodes-topics-services.md` with Publisher and Subscriber snippets and descriptions

### Phase 4: User Story 2 - Use ROS 2 Package Boilerplate
**Goal**: Complete the package structure for student use (P2).
**Independent Test**: Run `colcon build` on the `physical_ai_examples` directory.

- [x] T009 [P] [US2] Create standard ROS 2 lint tests in `docs/ros2/physical_ai_examples/test/`
- [x] T010 [US2] Update `docs/ros2/overview.md` with download and build instructions for the boilerplate

### Phase 5: User Story 3 - Implement Advanced VLA Logic
**Goal**: Add complex VLA integration examples (P3).
**Independent Test**: Verify VLA snippets render in `docs/vla/llm-planning.md`.

- [x] T011 [P] [US3] Implement mock VLA logic in `docs/ros2/physical_ai_examples/physical_ai_examples/vla_planner.py`
- [x] T012 [US3] Update `docs/vla/llm-planning.md` with LLM-to-Robot planning snippets

### Phase 6: Polish
**Goal**: Final verification and cross-cutting checks.

- [x] T013 Perform manual `colcon build` verification on the final package
- [x] T014 Run `npm run build` to verify Docusaurus rendering and "Copy" button functionality

## Dependencies

1. **Setup** (T001-T002) MUST complete before any content creation.
2. **Foundational** (T003-T005) MUST complete before US1 and US3 implementation tasks.
3. **US1**, **US2**, and **US3** phases are independent but follow priority order for delivery.

## Implementation Strategy

1.  **MVP Scope**: Complete Phases 1, 2, and 3. This provides the most critical learning value (basic nodes).
2.  **Boilerplate Delivery**: Phase 4 enables students to start their own projects.
3.  **Advanced Content**: Phase 5 adds the "Physical AI" specialization content.
