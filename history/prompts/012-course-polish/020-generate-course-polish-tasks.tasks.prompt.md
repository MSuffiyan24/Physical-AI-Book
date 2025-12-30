---
id: 20
title: generate course polish tasks
stage: tasks
date: 2025-12-28
surface: agent
model: gemini-2.0-flash-thinking-exp
feature: 012-course-polish
branch: 012-course-polish
user: Suffiyan
command: /sp.tasks
labels: ["tasks", "documentation", "polish"]
links:
  spec: specs/012-course-polish/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/012-course-polish/tasks.md
tests:
  - Task format validation
---

## Prompt

$ARGUMENTS (Generate tasks for Final course polish: fill thin sections, improve explanations, add cross-links, examples, and learning flow)

## Response snapshot

Generated an actionable, dependency-ordered tasks.md for the "Final Course Polish" feature. Organized tasks into 6 phases, prioritizing content expansion (US1) and learning flow (US2). Total of 21 tasks identified with strict checklist formatting and file paths.

## Outcome

- ✅ Impact: High. Provided a clear roadmap for finalizing and professionalizing the course content.
- 🧪 Tests: Validated task format and story alignment.
- 📁 Files: Created tasks.md.
- 🔁 Next prompts: Analyze for consistency (/sp.analyze) or start implementation (/sp.implement).
- 🧠 Reflection: Defining the "Baseline Audit" phase (T001-T003) ensures that the polish phase has measurable delta to compare against.

## Evaluation notes (flywheel)

- Failure modes observed: Shell tool issues (node-pty) prevented script execution; manual file tools used.
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null
