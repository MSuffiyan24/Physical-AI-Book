# Implementation Plan: Final Course Polish & Refinement

**Branch**: `012-course-polish` | **Date**: 2025-12-28 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `specs/012-course-polish/spec.md`

## Summary

This feature focuses on final refinement of the Physical AI Book. It addresses "thin" sections in the advanced modules (VLA, Humanoids), improves technical explanations with examples, ensures a logical learning flow via sidebar auditing, and implements comprehensive bidirectional cross-linking across all modules.

## Technical Context

**Language/Version**: Markdown (Docusaurus v3)
**Primary Dependencies**: Docusaurus, Node.js (for builds)
**Storage**: N/A (Filesystem)
**Testing**: `npm run build` for broken link detection, manual readability audit
**Target Platform**: Static Web (GitHub Pages/Vercel)
**Project Type**: Documentation
**Performance Goals**: N/A
**Constraints**: Adherence to the "tutorial-first" principle from the constitution
**Scale/Scope**: ~30-40 Markdown files across 5 modules

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- [x] **Accessibility & Simplicity**: The "tutorial-first" approach is central to this polish phase.
- [x] **Integration Testing**: Bidirectional cross-links serve as integration points between modules.
- [x] **CLI Interface**: Build and link-check scripts are CLI-driven.

## Project Structure

### Documentation (this feature)

```text
specs/012-course-polish/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
└── tasks.md             # Phase 2 output
```

### Source Code (repository root)

```text
docs/
├── humanoids/           # Targeted for expansion
├── isaac/               # Targeted for cross-linking
├── ros2/                # Targeted for prerequisites and cross-linking
├── simulation/          # Targeted for examples
└── vla/                 # Targeted for expansion (Critical P1)
sidebars.js              # Targeted for learning flow audit
```

**Structure Decision**: No new directories; modifications strictly within existing `docs/` and root config files.
