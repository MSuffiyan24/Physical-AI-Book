# Research: Final Course Polish & Refinement

## Decision: Documentation Expansion Strategy
**Decision**: Prioritize VLA and Humanoid modules for deep-dive content expansion.
**Rationale**: These are identified as P1 in the spec because they represent the "advanced" value proposition of the book.
**Alternatives considered**: 
- *Equal expansion across all modules*: Rejected because foundational modules (ROS 2, Isaac) are already more mature.

## Decision: Cross-Linking Mechanism
**Decision**: Use standard Docusaurus relative file paths for cross-linking.
**Rationale**: Ensures links remain functional even if the base URL changes or if the docs are viewed in a different environment.
**Alternatives considered**:
- *Absolute URLs*: Brittle and breaks local development.

## Decision: Learning Flow Definition
**Decision**: The flow will follow: Hardware -> ROS 2 -> Simulation -> Isaac Sim -> VLA -> Humanoids.
**Rationale**: Matches the logical progression from physical basics to advanced software control.
**Alternatives considered**:
- *VLA before Simulation*: Rejected because VLA relies heavily on simulation data and grounding.

## Decision: Example Placement
**Decision**: Every sub-module will contain at least one "Copy-Pasteable" code block or command sequence.
**Rationale**: Aligns with the "tutorial-first" constitution principle.
