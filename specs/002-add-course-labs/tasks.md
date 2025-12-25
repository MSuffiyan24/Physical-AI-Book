# Tasks: Add hands-on labs and exercises

**Feature Branch**: `002-add-course-labs`
**Spec**: [spec.md](spec.md)
**Plan**: [plan.md](plan.md)

## Phases

### Phase 1: Setup
**Goal**: Verify target files exist and are ready for modification.

- [x] T001 Verify `docs/humanoids/locomotion.md` exists and has content
- [x] T002 Verify `docs/vla/voice-to-action.md` exists and has content
- [x] T003 Verify `docs/isaac/nav2.md` exists and has content

### Phase 2: User Story 1 - Humanoid Robot Simulation Lab
**Goal**: Add ZMP stability lab to the Locomotion page (P1).
**Independent Test**: Verify "Hands-on Lab: ZMP Stability" section appears in `docs/humanoids/locomotion.md` with correct structure.

- [x] T004 [US1] Append "Hands-on Lab: ZMP Stability in Isaac Sim" section to `docs/humanoids/locomotion.md`
- [x] T005 [US1] Add "Goal" and "Prerequisites" subsections to Locomotion lab
- [x] T006 [US1] Add "Steps" with Python code snippet for ZMP calculation/validation to Locomotion lab
- [x] T007 [US1] Add "Expected Outcome" describing stable gait visualization to Locomotion lab

### Phase 3: User Story 2 - Voice-to-Action Integration Lab
**Goal**: Add Voice Command Pipeline lab to the Voice-to-Action page (P2).
**Independent Test**: Verify "Hands-on Lab: Voice Command Pipeline" section appears in `docs/vla/voice-to-action.md` with runnable code.

- [x] T008 [US2] Append "Hands-on Lab: Building a Voice Command Pipeline" section to `docs/vla/voice-to-action.md`
- [x] T009 [US2] Add "Goal" and "Prerequisites" subsections to Voice-to-Action lab
- [x] T010 [US2] Add "Steps" with Python code snippet for Text-to-Intent mapping to Voice-to-Action lab
- [x] T011 [US2] Add "Expected Outcome" describing successful intent recognition to Voice-to-Action lab

### Phase 4: User Story 3 - ROS 2 Navigation Lab
**Goal**: Add Nav2 Configuration lab to the Nav2 page (P3).
**Independent Test**: Verify "Hands-on Lab: Configuring Nav2" section appears in `docs/isaac/nav2.md` with YAML config.

- [x] T012 [P] [US3] Append "Hands-on Lab: Configuring Nav2 for a Differential Drive Robot" section to `docs/isaac/nav2.md`
- [x] T013 [P] [US3] Add "Goal" and "Prerequisites" subsections to Nav2 lab
- [x] T014 [P] [US3] Add "Steps" with YAML configuration snippet to Nav2 lab
- [x] T015 [P] [US3] Add "Challenge" task for parameter tuning to Nav2 lab
- [x] T016 [P] [US3] Add "Expected Outcome" describing successful path planning to Nav2 lab

### Phase 5: Polish
**Goal**: Verify rendering and links.

- [x] T017 Run `npm start` and manually verify all 3 labs render correctly with proper formatting
- [x] T018 Check that all prerequisite links in the new labs point to valid pages

## Dependencies

1. **Setup** (T001-T003) MUST complete first.
2. **US1**, **US2**, **US3** phases can be executed in parallel as they touch different files, but priority order is US1 -> US2 -> US3.

## Implementation Strategy

1.  **Incremental**: Implement one lab at a time, verifying the markdown rendering after each story.
2.  **Content-First**: Focus on the quality of the instructions and code snippets.
3.  **Verification**: Use the local Docusaurus server to check the final output.
