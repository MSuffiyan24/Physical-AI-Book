# Tasks: Full Vision-Language-Action (VLA) Module Content

**Input**: Design documents from `specs/010-vla-robotics-content/`
**Prerequisites**: plan.md (required), spec.md (required), research.md, data-model.md

**Tests**: Manual verification steps are included in `quickstart.md`. Performance benchmarking is integrated into US2.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create documentation directory `docs/vla/`
- [X] T002 Initialize placeholder files for `vla-overview.md`, `openvla-setup.md`, `inference-node.md`, `sim-manipulation.md`, and `prompt-engineering.md` in `docs/vla/`
- [X] T003 [P] Create Dockerfile for VLA inference with PyTorch and bitsandbytes in `docker/vla/Dockerfile`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure and base classes for inference

- [X] T004 Implement model loading utility with quantization support in `scripts/vla_loader.py`
- [X] T005 [P] Create ROS 2 message definitions for task prompts (if custom needed) or use `std_msgs` in `physical_ai_vla/msg/`

---

## Phase 3: User Story 1 - Learning VLA Fundamentals (Priority: P1)

**Goal**: Establish theoretical foundation for VLA models.

**Independent Test**: Users can follow `docs/vla/vla-overview.md` to understand ViT and action tokenization.

### Implementation for User Story 1

- [X] T006 [P] [US1] Write guide for VLA Architecture (ViT, LLM, Tokenization) in `docs/vla/vla-overview.md`
- [X] T007 [P] [US1] Document robotics datasets (RT-X, etc.) used for VLA pre-training in `docs/vla/vla-overview.md`

**Checkpoint**: User Story 1 documentation is complete.

---

## Phase 4: User Story 2 - Model Integration & ROS 2 Inference (Priority: P1) 🎯 MVP

**Goal**: Implement real-time VLA inference in a ROS 2 system.

**Independent Test**: Run `inference_node.py` and verify action tokens are published to `/joint_commands`.

### Implementation for User Story 2

- [X] T008 [P] [US2] Write OpenVLA installation and quantization guide in `docs/vla/openvla-setup.md`
- [X] T009 [US2] Implement ROS 2 Inference Node with async image subscriber in `physical_ai_vla/inference_node.py`
- [X] T010 [US2] Integrate `vla_loader.py` into the inference node for 4-bit model execution
- [X] T011 [US2] Add latency benchmarking and logging to the inference loop in `physical_ai_vla/inference_node.py`

**Checkpoint**: User Story 2 functional. Inference runs within the ROS ecosystem.

---

## Phase 5: User Story 3 - Task Execution in Simulation (Priority: P2)

**Goal**: Validate VLA task grounding in Isaac Sim.

**Independent Test**: Robot successfully picks up a red cube in simulation via language command.

### Implementation for User Story 3

- [X] T012 [P] [US3] Write guide for Isaac Sim "Red Cube" scene setup in `docs/vla/sim-manipulation.md`
- [X] T013 [US3] Configure Isaac Sim ROS 2 Bridge for camera and joint state publishing in `docs/vla/sim-manipulation.md`
- [X] T014 [US3] Create evaluation script for "pick and place" success rate in `scripts/vla_eval.py`

**Checkpoint**: User Story 3 functional. Tasks are grounded in physical simulation.

---

## Phase 6: User Story 4 - Synthetic Training & Fine-Tuning (Priority: P3)

**Goal**: Guide users through the fine-tuning process for custom hardware.

**Independent Test**: Users can generate a sample dataset folder in the format required by OpenVLA.

### Implementation for User Story 4

- [X] T015 [P] [US4] Write training and dataset generation guide in `docs/vla/fine-tuning.md`
- [X] T016 [US4] Document fine-tuning hyperparameters and hardware requirements in `docs/vla/fine-tuning.md`

**Checkpoint**: All user stories functional.

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T017 [P] Update `sidebars.js` to include the VLA category and new pages
- [X] T018 Write "Prompt Engineering for Robotics" guide in `docs/vla/prompt-engineering.md`
- [X] T019 Review all VLA docs for terminology consistency and link validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies.
- **Foundational (Phase 2)**: Depends on Setup.
- **User Stories (Phase 3-6)**: Depend on Foundational.
  - US2 (Inference) is the highest priority MVP.
  - US3 (Simulation) depends on US2.
- **Polish (Final Phase)**: Depends on all stories.

### Parallel Opportunities

- T006, T007 (US1 Docs) can run in parallel with US2 code.
- T012 (Sim Setup) can run in parallel with US2 code.

---

## Implementation Strategy

### MVP First (User Story 2 Only)

1. Complete Phase 1 & 2.
2. Complete Phase 4 (ROS 2 Inference).
3. Validate latency and action token publishing.

### Incremental Delivery

1. Add Theoretical Docs (Phase 3).
2. Add Simulation Scenarios (Phase 5).
3. Add Fine-Tuning Guide (Phase 6).
