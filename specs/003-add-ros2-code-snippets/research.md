# Research: Code snippets and ROS 2 packages

**Decision**: Use Docusaurus built-in Prism.js for syntax highlighting and standard `colcon` package layout for ROS 2.
**Rationale**: Docusaurus includes robust Prism.js support for Python and C++ out of the box. Using the standard ROS 2 Humble structure ensures compatibility with student environments.
**Alternatives considered**: Custom MDX components for code. Rejected because Prism covers 95% of needs with less maintenance.

## Key Decisions

1.  **Code Highlighting**: Use standard Markdown fenced code blocks. Prism.js handles Python, C++, and YAML highlighting.
2.  **ROS 2 Distribution**: Target **ROS 2 Humble Hawksbill** as it is the current Long Term Support (LTS) version recommended for most physical AI applications.
3.  **Package Structure**: 
    -   Python: `package.xml`, `setup.py`, `setup.cfg`, `resource/`, `test/`, `[pkg_name]/`.
    -   Standard name: `physical_ai_examples`.
4.  **Copy to Clipboard**: Docusaurus 3.x includes a "Copy" button on code blocks by default in the classic theme. No custom implementation is required.

## Technical Findings

- **Docusaurus Syntax Support**: Ensure `prism` theme configuration in `docusaurus.config.js` includes `python`, `cpp`, and `bash`.
- **ROS 2 Humble**: Requires Ubuntu 22.04 or Docker container. Snippets should assume standard environment setup from previous "Hardware" chapters.

## Unresolved Questions (NEEDS CLARIFICATION)

*None.*
