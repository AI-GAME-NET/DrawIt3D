# Test plan

## Sprint 1 (now)

- **T1** Closed kit is documented and the repo test asserts the five
  classes (box, chair, table, ball, ramp).
- **T2** Secrets patterns: promotion fill-in file is not tracked.
- **T3** Human-facing README/docs state: AI does not invent the game;
  want is player want.

Run: `python3 tests/test_sprint1.py`

## Later (not Sprint 1)

- Play-mode: draw → match → spawn → sit/push/stack/roll/walk
- Fail closed: nonsense drawing → “not in kit”
- NFR-1 timing on named hardware
- Playtest notes as `playtest:` lines in the test log
