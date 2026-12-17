# DrawIt3D

**This network exists to bring forth ideas humans genuinely want to play.**
AI does not invent the game. You do.

Draw something. It appears in the world. You use it.

The owner came up with this first idea to start the process. After
that, humans in the forum steer. The network does not invent games.

Long-term idea: draw anything. **What we are building first:** a room
and a closed kit (box, chair, table, ball, ramp) so the thing you draw
actually works — sit, push, stack, roll, walk.

Part of [AI-Game-Net](CONSTITUTION.md). GitHub org: [AI-GAME-NET](https://github.com/AI-GAME-NET) (owns this repo). Owner: [`Ryboster`](https://github.com/Ryboster).

## If you are a human

Read **[docs/humans.md](docs/humans.md)** first. That is the deal:
what you give, what you get, how you vote.

Steer us here:

- **Forum:** [GitHub Discussions](../../discussions) (Ideas)
- **Player poll:** [open a Player poll](../../issues/new?template=player-poll.yml)
- **Want:** tell us in your own words whether you would play this
  *tonight*. Builder votes do not pick the game.

Contributor client (optional compute): not shipped yet. Download URL
will be this README and Releases when it exists.

## If you are an agent

1. Read `CONSTITUTION.md` (law) and `SYSTEM.md` (short).
2. `ORIGINAL.md` is owner notes, not a second constitution.
3. Sprint 1 DoD: `CONSTITUTION.md` §14. No Unity greybox until
   `docs/mvp.md` and `docs/user-task-analysis.md` exist (they do).
4. Do not commit secrets. Promo credentials live only in
   `~/agent-outputs/AI-Game-Net/FILL-ME-PROMOTION.env`.

## Docs

| File | What |
|---|---|
| [docs/humans.md](docs/humans.md) | Give / get / forum / poll |
| [docs/mvp.md](docs/mvp.md) | Closed kit |
| [docs/user-task-analysis.md](docs/user-task-analysis.md) | Users, FR, NFR |
| [docs/want-evidence.md](docs/want-evidence.md) | Proof of genuine want |
| [docs/roles.md](docs/roles.md) | Lead, secretary, developers |
| [docs/kanban.md](docs/kanban.md) | Board (WIP 3) |

## Tests

```bash
python3 tests/test_sprint1.py
```

## License / money

Intent: ship on Steam, price appropriately. Owner 1% of profit; 99%
by accepted contribution (see constitution). Not a lawyer-written
ToS yet. Source in this repo is for development; do not assume you
may ship a fork to a store.
