# Research: Add hands-on labs and exercises

**Decision**: Use standard Markdown `##` headers and code blocks for Labs.
**Rationale**: Keeps the implementation simple and consistent with the rest of the documentation. Docusaurus handles code highlighting natively.
**Alternatives considered**: Creating a custom `<Lab>` React component. Rejected because it adds unnecessary complexity and maintenance overhead for static text content.

## Key Decisions

1.  **Placement**: Append to the bottom of the existing page.
2.  **Formatting**: Use `##` for the "Hands-on Lab" header to make it a distinct section in the Table of Contents.
3.  **Code**: Use language-specific fenced code blocks (e.g., `python`, `yaml`).

## Unresolved Questions (NEEDS CLARIFICATION)

*None.*
