# Tasks: Final Course Polish & Refinement

**Input**: Design documents from `specs/012-course-polish/`
**Prerequisites**: plan.md (required), spec.md (required), research.md, data-model.md, quickstart.md, content-standards.yaml

**Tests**: Build verification and automated audit scripts defined in `quickstart.md`.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)

## Phase 1: Setup (Baseline Audit)

**Purpose**: Initial project state assessment and placeholder identification

- [X] T001 Audit `docs/` for all `TODO`, `PLACEHOLDER`, and `TBD` markers using `grep`
- [X] T002 Verify `npm run build` succeeds on current baseline to identify existing broken links
- [X] T003 [P] Document current word counts for all files in `docs/vla/` and `docs/humanoids/`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure for content standards

- [X] T004 Add "Prerequisites" section template to all advanced modules in `docs/vla/` and `docs/humanoids/`
- [X] T005 [P] Audit `sidebars.js` for logical progression (Hardware -> ROS 2 -> Sim -> Isaac -> VLA -> Humanoids)

---

## Phase 3: User Story 1 - Clarity for Complex Concepts (Priority: P1) 🎯 MVP

**Goal**: Expand advanced modules with detailed explanations and examples.

**Independent Test**: `docs/vla/overview.md` exceeds 300 words and contains a clear architecture diagram/description.

### Implementation for User Story 1

- [X] T006 [P] [US1] Expand VLA overview with ViT/LLM architecture details in `docs/vla/overview.md`
- [X] T007 [P] [US1] Add practical inference example to `docs/vla/overview.md`
- [X] T008 [P] [US1] Expand Humanoid kinematics and balance sections with physical formulas/diagrams in `docs/humanoids/`
- [X] T009 [P] [US1] Add YAML configuration examples for ROS 2 nodes in `docs/ros2/overview.md`
- [X] T010 [US1] Resolve all "thin" sub-sections in `docs/simulation/` and `docs/isaac/`

**Checkpoint**: Advanced modules provide sufficient technical depth for a professional course.

---

## Phase 4: User Story 2 - Cohesive Learning Path (Priority: P1)

**Goal**: Ensure a logical progression through the course via sidebar and internal navigation.

**Independent Test**: Sidebar matches Research Decision 3 and every page ends with a "Next Step" link.

### Implementation for User Story 2

- [X] T011 Update `sidebars.js` to reflect the ratified learning flow
- [X] T012 [P] [US2] Add "Next Step" links at the end of all files in `docs/ros2/`
- [X] T013 [P] [US2] Add "Next Step" links at the end of all files in `docs/simulation/`
- [X] T014 [P] [US2] Add "Next Step" links at the end of all files in `docs/vla/`

**Checkpoint**: Navigation flow is seamless from intro to advanced topics.

---

## Phase 5: User Story 3 - Contextual Navigation (Priority: P2)

**Goal**: Implement bidirectional cross-linking between modules.

**Independent Test**: 5 random technical terms in VLA/Humanoid modules link back to ROS 2/Isaac Sim foundations.

### Implementation for User Story 3

- [X] T015 [P] [US3] Add cross-links from `docs/vla/` to relevant ROS 2 message definitions in `docs/ros2/`
- [X] T016 [P] [US3] Add cross-links from `docs/humanoids/` to Isaac Sim bridge docs in `docs/isaac/`
- [X] T017 [P] [US3] Add links from `docs/simulation/` back to foundational physics concepts in `docs/intro.md`

**Checkpoint**: The book functions as a cohesive technical reference.

---

## Phase 6: Polish & Final Validation

**Purpose**: Quality assurance and final cleanup

- [X] T018 Remove all `TODO` and placeholder markers identified in T001
- [X] T019 Run `npm run build` to verify all new cross-links are valid
- [X] T020 [P] Conduct final word count audit to ensure compliance with SC-001
- [X] T021 Validate `sidebars.js` rendering on local dev server

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies.
- **Foundational (Phase 2)**: Depends on Phase 1 completion.
- **User Stories (Phase 3-5)**: All depend on Foundational (Phase 2).
  - US1 (Clarity) and US2 (Flow) are P1 and should be prioritized.
  - US3 (Navigation) can run in parallel with US1/US2.
- **Polish (Final Phase)**: Depends on all User Stories.

### Parallel Opportunities

- T006, T007, T008, T009 (Content expansion) can run in parallel.
- T012, T013, T014 (Navigation links) can run in parallel.
- T015, T016, T017 (Cross-linking) can run in parallel.

---

## Implementation Strategy

### MVP First (User Story 1 & 2)

1. Complete Phase 1 & 2.
2. Complete Phase 3 (Expansion) and Phase 4 (Flow).
3. Verify site build and word counts.

### Incremental Delivery

1. Foundation ready (Phase 2).
2. Advanced content expanded (Phase 3).
3. Navigation flow implemented (Phase 4).
4. Cross-links added (Phase 5).
5. Final audit (Phase 6).
