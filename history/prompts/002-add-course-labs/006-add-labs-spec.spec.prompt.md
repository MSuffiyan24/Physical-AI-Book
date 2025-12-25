---
id: 006
title: add-labs-spec
stage: spec
date: 2025-12-25
surface: agent
model: gemini-2.0-flash-exp
feature: add-course-labs
branch: 002-add-course-labs
user: Suffiyan
command: /sp.specify
labels: ["spec","content","labs"]
links:
  spec: specs/002-add-course-labs/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/002-add-course-labs/spec.md
 - specs/002-add-course-labs/checklists/requirements.md
tests:
 - null
---

## Prompt

Add hands-on labs and exercises to existing Physical AI & Humanoid Robotics course chapters

## Response snapshot

Created feature branch `002-add-course-labs` and specification for adding hands-on labs to Humanoids, VLA, and Isaac/Nav2 chapters. Defined user stories for simulation, voice integration, and navigation configuration. Validated with checklist.

## Outcome

- ✅ Impact: Defined 3 key labs to enhance practical learning.
- 🧪 Tests: N/A
- 📁 Files: Created spec.md and checklist/requirements.md
- 🔁 Next prompts: /sp.plan
- 🧠 Reflection: Clear content-focused feature.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): default
- Next experiment (smallest change to try): N/A
