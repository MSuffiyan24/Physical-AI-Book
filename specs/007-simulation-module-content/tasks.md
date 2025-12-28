# Tasks: Full Simulation (Gazebo & Unity) Module Content

**Input**: Design documents from `specs/007-simulation-module-content/`
**Prerequisites**: plan.md (required), spec.md (required), research.md, data-model.md

**Tests**: Manual verification steps are included in `quickstart.md`.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create documentation directory `docs/simulation/`
- [x] T002 Initialize placeholder files for `gazebo.md`, `unity-setup.md`, `unity-bridge.md`, `sensors-sim.md`, and `troubleshooting.md` in `docs/simulation/`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core documentation standards and shared concepts

- [x] T003 Research and document minimal hardware/GPU requirements for simulation in `docs/simulation/troubleshooting.md`
- [x] T004 Create introduction to simulation environments in `docs/simulation/intro.md` (if needed) or within `gazebo.md`

---

## Phase 3: User Story 1 - Standard ROS 2 Simulation with Gazebo (Priority: P1) 🎯 MVP

**Goal**: Implement Gazebo setup and usage documentation.

**Independent Test**: Users can follow `docs/simulation/gazebo.md` to install Gazebo Harmonic and spawn a robot.

### Implementation for User Story 1

- [x] T005 [P] [US1] Write installation guide for Gazebo Harmonic (LTS) in `docs/simulation/gazebo.md`
- [x] T006 [US1] Document SDF vs URDF concepts and conversion in `docs/simulation/gazebo.md`
- [x] T007 [US1] Create guide for running `ros_gz_sim` and spawning robots via CLI in `docs/simulation/gazebo.md`
- [x] T008 [US1] Add "Bridging Topics" section for `ros_gz_bridge` usage in `docs/simulation/gazebo.md`

**Checkpoint**: User Story 1 documentation is complete and verifiable.

---

## Phase 4: User Story 2 - High-Fidelity Humanoid Simulation with Unity (Priority: P2)

**Goal**: Implement Unity setup documentation.

**Independent Test**: Users can install Unity 2022.3 LTS and Robotics Hub packages following `docs/simulation/unity-setup.md`.

### Implementation for User Story 2

- [x] T009 [P] [US2] Write installation guide for Unity Hub and Unity Editor (2022.3 LTS) in `docs/simulation/unity-setup.md`
- [x] T010 [US2] Document Unity Robotics Hub package installation (URDF Importer, TCP Connector) in `docs/simulation/unity-setup.md`
- [x] T011 [US2] Add guide for importing URDFs into Unity in `docs/simulation/unity-setup.md`

**Checkpoint**: User Story 2 documentation is complete.

---

## Phase 5: User Story 3 - Bridging ROS 2 and Unity (Priority: P2)

**Goal**: Document configuration for the ROS-Unity TCP bridge.

**Independent Test**: Users can establish a bidirectional connection between ROS 2 (WSL2) and Unity (Windows).

### Implementation for User Story 3

- [x] T012 [P] [US3] Document `ros_tcp_endpoint` installation and startup in `docs/simulation/unity-bridge.md`
- [x] T013 [US3] Write guide for Unity `ROSConnection` component configuration in `docs/simulation/unity-bridge.md`
- [x] T014 [US3] Document WSL2 networking (IP binding, Host/WSL IP) in `docs/simulation/unity-bridge.md`
- [x] T015 [US3] Create comprehensive troubleshooting section for bridge failures in `docs/simulation/troubleshooting.md`

**Checkpoint**: User Story 3 documentation is complete.

---

## Phase 6: User Story 4 - Sensor Simulation (Priority: P3)

**Goal**: Document sensor simulation in both Gazebo and Unity.

**Independent Test**: Users can subscribe to `/scan` and `/camera/image_raw` in ROS 2 from both simulators.

### Implementation for User Story 4

- [x] T016 [P] [US4] Write guide for Gazebo sensor plugins (Lidar, Camera) in `docs/simulation/sensors-sim.md`
- [x] T017 [P] [US4] Write guide for Unity sensor components (Raycast Lidar, Camera) in `docs/simulation/sensors-sim.md`
- [x] T018 [US4] Add verification section for echoing sensor topics in ROS 2 in `docs/simulation/sensors-sim.md`

**Checkpoint**: All user stories functional.

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T019 [P] Update `sidebars.js` to include the Simulation category and new pages
- [x] T020 Review all simulation docs for consistency in terminology (e.g., Jazzy/Harmonic)
- [x] T021 Validate all links and code blocks in simulation documentation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately.
- **Foundational (Phase 2)**: Depends on Setup completion.
- **User Stories (Phase 3-6)**: Depend on Foundational phase.
  - Phase 3 (US1) is the highest priority (MVP).
  - Phase 4 (US2) and Phase 5 (US3) are next.
  - Phase 6 (US4) depends on simulator setup completion.
- **Polish (Final Phase)**: Depends on all stories being complete.

### Parallel Opportunities

- T005, T009, T012 can start in parallel once T002 is done.
- Documentation for Gazebo (US1) and Unity (US2) can be developed independently.

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1 & 2.
2. Complete Phase 3 (Gazebo Simulation).
3. Validate Gazebo documentation.

### Incremental Delivery

1. Add Unity Setup (Phase 4).
2. Add ROS-Unity Bridge (Phase 5).
3. Add Sensor Simulation (Phase 6).
