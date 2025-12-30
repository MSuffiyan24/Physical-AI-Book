# Data Model: Documentation Structure

**Feature**: 012-course-polish

## Documentation Entities

### 1. Module (Category)
- **Attributes**: Title, Description, Prerequisites, Sidebars entry.
- **Relationships**: Contains multiple Pages.

### 2. Page (Leaf)
- **Attributes**: Path, Title, Content (min 300 words), Examples (min 1), Cross-links (min 2).
- **Constraints**: No `TODO` or `PLACEHOLDER` text.

## Module Relationships

| Source Module | Target Module | Link Type | Purpose |
|---------------|---------------|-----------|---------|
| ROS 2         | Simulation    | Forward   | Moving from code to sim |
| Simulation    | ROS 2         | Back      | Referencing topics/nodes |
| VLA           | Isaac Sim     | Back      | Data grounding |
| Humanoids     | VLA           | Integrated| Advanced control |

## Content Standards (Contract)

- **Explanatory Text**: Minimum 3 paragraphs per sub-section.
- **Examples**: Fenced code blocks with language identifiers.
- **Navigation**: "Next" links at the end of each major section.
