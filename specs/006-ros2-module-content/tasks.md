# Tasks: Full ROS 2 Module Content

**Input**: Design documents from `specs/006-ros2-module-content/`
**Prerequisites**: plan.md (required), spec.md (required), research.md, data-model.md, contracts/

**Tests**: Tests are included as build and lint checks, as well as verification steps, per the plan.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing.

## Format: `[ID] [P?] [Story?] Description`

- **[P]**: Can run in parallel
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create documentation directory structure `docs/ros2`
- [x] T002 Create package directory structure `docs/ros2/physical_ai_examples/physical_ai_examples` and `docs/ros2/physical_ai_examples/launch`
- [x] T003 Initialize ROS 2 package files (`package.xml`, `setup.py`, `setup.cfg`, `resource/physical_ai_examples`) in `docs/ros2/physical_ai_examples/`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

- [x] T004 Define empty placeholder files for all documentation pages in `docs/ros2/` to ensure linking works
- [x] T005 Setup `colcon` build configuration/ignore files if necessary to treat `docs/ros2/physical_ai_examples` as a package
- [x] T006 [P] Add `test_flake8.py`, `test_copyright.py`, `test_pep257.py` to `docs/ros2/physical_ai_examples/test/` (copy from existing or create new)

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Learning Core ROS 2 Concepts (Priority: P1) 🎯 MVP

**Goal**: Implement core ROS 2 concepts documentation and examples (Actions, Services).

**Independent Test**: Build package, run action/service examples, read docs.

### Implementation for User Story 1

- [x] T007 [US1] Write `docs/ros2/actions.md` covering concepts, goal cycle, and CLI
- [x] T008 [US1] Write `docs/ros2/nodes-topics-services.md` (Update or Create if missing) covering sync/async comms
- [x] T009 [P] [US1] Implement `simple_action_server.py` in `docs/ros2/physical_ai_examples/physical_ai_examples/`
- [x] T010 [P] [US1] Implement `simple_action_client.py` in `docs/ros2/physical_ai_examples/physical_ai_examples/`
- [x] T011 [P] [US1] Implement `simple_service_server.py` in `docs/ros2/physical_ai_examples/physical_ai_examples/`
- [x] T012 [P] [US1] Implement `simple_service_client.py` in `docs/ros2/physical_ai_examples/physical_ai_examples/`
- [x] T013 [US1] Register new nodes (action/service server/client) in `setup.py` entry_points
- [x] T014 [US1] Verify build with `colcon build` and linting with `colcon test`

**Checkpoint**: User Story 1 functional. Action/Service examples runnable.

---

## Phase 4: User Story 2 - System Configuration and Launch (Priority: P1)

**Goal**: Implement Launch and Parameter documentation and examples.

**Independent Test**: Run launch file, run param node with arguments.

### Implementation for User Story 2

- [x] T015 [US2] Write `docs/ros2/parameters.md` covering CLI, YAML, and Python API
- [x] T016 [US2] Write `docs/ros2/launch.md` covering Python launch files and arguments
- [x] T017 [P] [US2] Implement `param_node.py` in `docs/ros2/physical_ai_examples/physical_ai_examples/`
- [x] T018 [P] [US2] Implement `multi_node_launch.py` in `docs/ros2/physical_ai_examples/launch/`
- [x] T019 [US2] Register `param_node` in `setup.py` and ensure launch files are installed in `setup.py` data_files
- [x] T020 [US2] Verify launch file execution

**Checkpoint**: User Story 2 functional. Launch and Param examples runnable.

---

## Phase 5: User Story 3 - Robot Description and Spatial Awareness (Priority: P2)

**Goal**: Implement URDF and TF2 documentation (Conceptual).

**Independent Test**: Read docs (Visualization examples depend on external tools, focusing on docs/concepts here).

### Implementation for User Story 3

- [x] T021 [US3] Write `docs/ros2/urdf-tf2.md` covering Robot Description, Joint States, and TF Tree
- [x] T022 [US3] Create simple URDF/Xacro snippet example in documentation
- [x] T023 [US3] Add "Visualize in RViz" section to `urdf-tf2.md`

**Checkpoint**: User Story 3 functional (Documentation only).

---

## Phase 6: User Story 4 - Navigation and Control (Priority: P2)

**Goal**: Implement ROS 2 Control and Nav2 documentation (Conceptual).

**Independent Test**: Read docs.

### Implementation for User Story 4

- [x] T024 [US4] Write `docs/ros2/ros2-control.md` overview
- [x] T025 [US4] Write `docs/ros2/nav2-overview.md` overview
- [x] T026 [US4] Add architecture diagrams (mermaid or description) to Nav2 and Control docs

**Checkpoint**: All user stories functional.

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T027 [P] Update `docs/sidebars.js` to include new ROS 2 pages
- [x] T028 Run `quickstart.md` steps to validate full flow
- [x] T029 Ensure all Python files pass `flake8`
- [x] T030 Add README to `docs/ros2/physical_ai_examples/` explaining the package

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies.
- **Foundational (Phase 2)**: Depends on Setup. Blocks all stories.
- **User Stories (Phase 3-6)**: All depend on Foundational.
  - US1 and US2 are P1 (High Priority).
  - US3 and US4 are P2 (Medium Priority).

### Parallel Opportunities

- T009, T010, T011, T012 (US1 Code) can run in parallel.
- T017, T018 (US2 Code) can run in parallel.
- US3 and US4 (Docs only) can be written in parallel with US1/US2 code if multiple writers exist.

## Implementation Strategy

### MVP First (User Stories 1 & 2)

1. Setup & Foundational.
2. Implement US1 (Actions/Services) - Core ROS 2 comms.
3. Implement US2 (Launch/Params) - Core configuration.
4. Validate Package Build & Run.

### Incremental Delivery

1. Foundation.
2. US1 -> Verify `ros2 run`.
3. US2 -> Verify `ros2 launch`.
4. US3 -> Verify Docs.
5. US4 -> Verify Docs.
