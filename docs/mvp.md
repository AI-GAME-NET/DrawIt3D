# DrawIt3D MVP

Bounded slice. Not “draw anything.” Expanding the kit is a **player
poll with want-evidence**, not a developer whim.

## Fantasy

You draw. A thing appears. You use it.

## Place

One room: floor, walls, light, a draw surface, a spawn pad, enough
space to walk and sit.

## Closed kit

The drawing is matched to the nearest class. An **authored prefab**
spawns with colliders and **one** use:

| Class | Use |
|---|---|
| Box / crate | Push, stack |
| Chair | Sit |
| Table | Put a box on it |
| Ball | Rolls, can be pushed |
| Ramp | Walk up |

If the matcher is unsure: show “not in kit.” Do not spawn garbage.

## Out of MVP

Creatures, vehicles, fluids, fire, arbitrary tools, weapons,
multiplayer, open-ended neural “real life,” anything not in the kit.

## Done when

A stranger can draw, get a kit object, and use it (sit / push / stack
/ roll / walk) without a developer standing next to them. Want-evidence
for this fantasy is logged (may still be `unproven`).
