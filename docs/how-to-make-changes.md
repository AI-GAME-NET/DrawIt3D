# How to make changes

1. Card on the Kanban, in scope of current MVP/sprint.
2. Game-direction cards need **poll id + want-evidence id**.
3. Branch from `main`: `feat/<card>` or `fix/<card>`.
4. Implement only that card.
5. Tests in the same change. Run `python3 tests/test_sprint1.py`
   (plus any new tests).
6. Open a PR. Do not merge your own work if you are also lead.
7. Wait for secretary review.

Do not: invent a game idea, expand the kit, commit secrets, edit
`CONSTITUTION.md` in the same PR as a feature.
