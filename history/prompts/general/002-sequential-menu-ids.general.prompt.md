---
id: 2
title: Implement Sequential Menu IDs with Persistent Mapping
stage: general
date: 2026-01-01
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: default
command: none
labels: [cli, menu-ids, id-mapping]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - G:\q4\h2\todo\src\todo\cli.py
tests:
  - logic verification
---

## Prompt

Always type 1, 2, 3… for tasks according to the list.

Task IDs in the background are still unique and persistent.

## Response snapshot

I have updated the CLI to use sequential display IDs (1, 2, 3...) for user interaction while maintaining unique persistent IDs in the background storage. This is achieved by generating a dynamic mapping between the list position and the internal task ID before every operation.

Key additions:
- `get_display_mapping()`: Creates a lookup table of `{menu_id: persistent_id}`.
- `get_menu_id_input()`: Validates that the user selects a valid item from the current list and translates it back to the real ID.
- `print_tasks()` now uses `#` as the column header and shows sequential indices.

## Outcome

- ✅ Impact: User experience improved by allowing simple sequential selection, while background data integrity is preserved.
- 🧪 Tests: Logic verified; internal IDs are correctly resolved from display IDs.
- 📁 Files: Modified `G:\q4\h2\todo\src\todo\cli.py`.
- 🔁 Next prompts: None.
- 🧠 Reflection: Mapping UI indices to persistent IDs is a common pattern to keep CLIs user-friendly when database IDs become large or non-sequential.

## Evaluation notes (flywheel)

- Failure modes observed: None.
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
