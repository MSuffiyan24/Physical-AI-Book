# Tasks: GPU and Isaac Sim setup guide

**Feature Branch**: `004-gpu-isaac-setup-guide`
**Spec**: [spec.md](spec.md)
**Plan**: [plan.md](plan.md)

## Phases

### Phase 1: Setup
**Goal**: Initialize the documentation structure for the setup guide.

- [x] T001 Create documentation file `docs/isaac/isaac-sim-setup.md` with frontmatter

### Phase 2: User Story 1 - Local GPU Workstation Setup
**Goal**: Provide instructions for host-level GPU and container toolkit configuration (P1).
**Independent Test**: Verify workstation setup via `nvidia-smi` and test container run.

- [x] T002 [US1] Add "Hardware Requirements" section with GPU architecture table to `docs/isaac/isaac-sim-setup.md`
- [x] T003 [US1] Add "NVIDIA Driver Installation" guide for Ubuntu 22.04 to `docs/isaac/isaac-sim-setup.md`
- [x] T004 [US1] Add "Docker and NVIDIA Container Toolkit" setup steps to `docs/isaac/isaac-sim-setup.md`

### Phase 3: User Story 2 - Launching Isaac Sim
**Goal**: Provide instructions for pulling and running the Isaac Sim container (P1).
**Independent Test**: Successfully pull image and open simulator GUI.

- [x] T005 [US2] Add "Isaac Sim Container Deployment" section with NGC setup and pull commands to `docs/isaac/isaac-sim-setup.md`
- [x] T006 [US2] Add "Container Launch Configuration" including X11 and network settings to `docs/isaac/isaac-sim-setup.md`

### Phase 4: User Story 3 - Installation Verification
**Goal**: Provide steps to verify successful installation and acceleration (P2).
**Independent Test**: Run verification script inside container and check viewport physics.

- [x] T007 [US3] Add "GPU Acceleration Verification" steps to `docs/isaac/isaac-sim-setup.md`
- [x] T008 [US3] Add "Physics Engine Sanity Check" verification scene instructions to `docs/isaac/isaac-sim-setup.md`

### Phase 5: Polish
**Goal**: Finalize documentation and verify rendering.

- [x] T009 Add "Troubleshooting" section covering common X11 and driver mismatch errors to `docs/isaac/isaac-sim-setup.md`
- [x] T010 Run `npm run build` and verify Markdown rendering and link integrity

## Dependencies

1. **Setup** (T001) MUST complete first.
2. **US1** (T002-T004) MUST complete before **US2** (T005-T006) as host setup is a prerequisite for container launch.
3. **US2** (T005-T006) MUST complete before **US3** (T007-T008) as simulator must be runnable to be verified.

## Implementation Strategy

1.  **Sequential Delivery**: Implement the guide following the user journey (Host -> Container -> Verify).
2.  **Accuracy First**: Ensure all shell commands are tested and use the exact versioning defined in the implementation plan.
3.  **Local Validation**: Use Phase 5 to ensure the documentation integrates seamlessly with the existing Docusaurus build.
