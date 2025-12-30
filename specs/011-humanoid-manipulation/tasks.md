# Tasks: Full Humanoid Manipulation Module

**Input**: Design documents from `specs/011-humanoid-manipulation/`
**Prerequisites**: plan.md (required), spec.md (required), research.md, data-model.md, contracts/

**Tests**: Performance benchmarking and success rate validation are integrated into user stories. Manual verification steps are included in `quickstart.md`.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project directories `docs/humanoids/` and `labs/humanoid_manipulation/`
- [X] T002 Setup ROS 2 package structure for `humanoid_manipulation` in `labs/humanoid_manipulation/`
- [X] T003 [P] Configure linting and formatting for Python and C++ in `labs/humanoid_manipulation/`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure and base classes for manipulation

- [X] T004 Implement base IK solver wrapper using Pinocchio in `labs/humanoid_manipulation/ik_solver.py`
- [X] T005 [P] Setup initial Isaac Sim bridge configuration for Unitree H1 in `docs/humanoids/simulation-integration.md`
- [X] T006 Create master launch file for manipulation components in `labs/humanoid_manipulation/manipulation.launch.py`

---

## Phase 3: User Story 1 - IK & Arm Control (Priority: P1) 🎯 MVP

**Goal**: Compute and execute collision-free arm trajectories for Unitree H1.

**Independent Test**: Provide target Cartesian pose and verify arm moves to it in simulation.

### Implementation for User Story 1

- [X] T007 [P] [US1] Write guide for IK and Arm Control (Pinocchio, Cartesian targets) in `docs/humanoids/ik-arm-control.md`
- [X] T008 [US1] Implement ROS 2 Arm Controller node in `labs/humanoid_manipulation/arm_controller.py`
- [X] T009 [US1] Integrate `ik_solver.py` into `arm_controller.py` for real-time target solving
- [X] T010 [US1] Implement joint trajectory execution logic in `arm_controller.py`

**Checkpoint**: User Story 1 functional. Arm reaches target poses in simulation.

---

## Phase 4: User Story 2 - Grasping & Hand Control (Priority: P1) 🎯 MVP

**Goal**: Control 3-finger underactuated hand to grasp objects.

**Independent Test**: Successfully pick up and hold a cube in simulation.

### Implementation for User Story 2

- [X] T011 [P] [US2] Write guide for Hand Control and Grasping strategies in `docs/humanoids/grasping-hand-control.md`
- [X] T012 [US2] Implement ROS 2 Hand Controller node in `labs/humanoid_manipulation/hand_controller.py`
- [X] T013 [US2] Implement grasp manager for state-based hand control (Open/Close/Pinch) in `labs/humanoid_manipulation/grasp_manager.py`

**Checkpoint**: User Story 2 functional. Hand interacts with objects in simulation.

---

## Phase 5: User Story 3 - Force Control & Contact Handling (Priority: P2)

**Goal**: Implement task-space impedance control for safe interaction.

**Independent Test**: Robot maintains steady contact force against a surface.

### Implementation for User Story 3

- [X] T014 [P] [US3] Write guide for Force and Impedance Control in `docs/humanoids/force-impedance-control.md`
- [X] T015 [US3] Implement ROS 2 Force Controller node in `labs/humanoid_manipulation/force_controller.py`
- [X] T016 [US3] Implement impedance control law (stiffness/damping) in `labs/humanoid_manipulation/force_controller.py`

**Checkpoint**: User Story 3 functional. Robot exhibits compliant behavior.

---

## Phase 6: User Story 4 - Full System Integration (Priority: P2)

**Goal**: Integrated pick-and-place pipeline in Isaac Sim.

**Independent Test**: Run a single launch file to execute a full pick and place sequence.

### Implementation for User Story 4

- [X] T017 [P] [US4] Write guide for full system integration and pick-and-place tasks in `docs/humanoids/simulation-integration.md`
- [X] T018 [US4] Create integrated launch file for full manipulation suite in `labs/humanoid_manipulation/full_manipulation.launch.py`
- [X] T019 [US4] Implement high-level pick-and-place sequence script in `labs/humanoid_manipulation/pick_and_place.py`

**Checkpoint**: User Story 4 functional. Full manipulation pipeline validated.

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Documentation cleanup and final validation

- [X] T020 [P] Update `sidebars.js` to include Humanoid Manipulation documentation
- [X] T021 Write "Manipulation Fundamentals" overview in `docs/humanoids/manipulation-overview.md`
- [X] T022 Review all documentation for terminology consistency and broken links

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies.
- **Foundational (Phase 2)**: Depends on Phase 1 completion.
- **User Stories (Phase 3-6)**: Depend on Phase 2.
  - US1 and US2 are P1 and should be prioritized as the MVP.
  - US3 and US4 depend on the components of US1/US2.
- **Polish (Final Phase)**: Depends on all stories.

### Parallel Opportunities

- T007, T011, T014 (Documentation) can start in parallel once Phase 2 is done.
- US1 and US2 implementation can proceed in parallel once foundational IK is ready.

---

## Implementation Strategy

### MVP First (User Stories 1 & 2)

1. Complete Phase 1 & 2.
2. Complete Phase 3 (IK/Arm) and Phase 4 (Hand/Grasp).
3. Validate "Reaching and Grasping" in simulation.

### Incremental Delivery

1. Add Force Control (Phase 5).
2. Add Integrated Pick-and-Place (Phase 6).
3. Final Polish (Phase 7).
