# Research: Final hackathon demo walkthrough

**Decision**: The demo walkthrough will be implemented as a dedicated documentation page at `docs/hackathon-demo.md`.
**Rationale**: Using a documentation page allows us to leverage the existing Docusaurus structure, ensuring judges can see the features in their native environment while following a curated narrative.
**Alternatives considered**: A separate slide deck or external site. Rejected because the primary goal is to showcase the *product* (the book), so the walkthrough should live *inside* the product.

## Key Decisions

1.  **Narrative Flow**:
    -   **Introduction**: High-level value proposition.
    -   **The Architecture**: Highlighting the automated folder-to-sidebar system.
    -   **Hands-on Learning**: Showcasing the 3 labs implemented.
    -   **Technical Standards**: Highlighting the ROS 2 packages and snippets.
    -   **Reproducibility**: Showcasing the GPU/Isaac Sim setup guide.
2.  **Visuals**: Use standard Markdown callouts (Admonitions) to highlight "Judge Notes".
3.  **Navigation**: Use relative links to all previously implemented chapters.

## Technical Findings

- **Docusaurus Redirects**: N/A. We will use a direct link in the sidebar or navbar if possible (though the spec says `docs/hackathon-demo.md`).
- **Sidebar Position**: Should be either first or last to be easily found.

## Unresolved Questions (NEEDS CLARIFICATION)

*None.*
