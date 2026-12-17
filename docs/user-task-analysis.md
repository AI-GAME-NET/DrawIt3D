# User & task analysis — DrawIt3D

## End users

1. **Players** who want to make a thing and use it in a 3D space.
2. **Idea-authors** in the forum who would play, not only watch AI.
3. **Compute contributors** (optional) running the client later.
4. **Owner** ([`Ryboster`](https://github.com/Ryboster)) — veto and store, not the idea monopoly.

## Expectations

- Drawing feels causal: stroke → object → use.
- The object does the obvious thing (chair → sit).
- The game is building *their* want, not a surprise genre.
- Failure is honest (“not in kit”), not a random mesh.

## Functional requirements

- **FR-1** Player can draw on the draw surface.
- **FR-2** Drawing is matched to the closed kit, or rejected.
- **FR-3** Matched class spawns the authored prefab on the pad.
- **FR-4** Uses work: sit, push, stack, roll, walk-up.
- **FR-5** Pause/README links forum + player poll.
- **FR-6** “Not in kit” when unsure (fail closed).

## Non-functional

- **NFR-1** First spawn within 60s on reference hardware (to be named
  in test plan once a machine is picked).
- **NFR-2** No secrets in client logs or git.
- **NFR-3** Drawing data not sold.
- **NFR-4** Matcher fails closed.
- **NFR-5** Token/compute waste is not a contribution.
