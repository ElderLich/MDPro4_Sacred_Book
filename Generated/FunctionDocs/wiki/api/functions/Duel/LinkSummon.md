# Duel.LinkSummon

## Signature

```lua
Duel.LinkSummon(int player, Card c, Group|nil materials, [Card|nil lcard], [int minc], [int maxc]) -> void
```

## Description

Performs a rule Link Summon for player and c using an optional material group, fixed material, and min/max constraints.
Use this in effect operations after checking Card.IsLinkSummonable. The selected Link Monster's registered procedure still controls final material selection and sends materials to the GY.
The core rejects this during the Damage Step, yields while the Summon is processed, and returns no Lua value.

## Parameters

- `player` `int` - Player performing the Link Summon.
- `c` `Card` - Link Monster to Link Summon.
- `materials` `Group|nil` - Optional temporary material pool. nil uses the Link Monster's normal procedure pool.
- `lcard` `Card|nil` optional - Optional fixed material that must be included in the selected group.
- `minc` `int` optional - Runtime minimum material-card count. default: 0
- `maxc` `int` optional - Runtime maximum material-card count. default: 0

## Source

- [`libduel.cpp:4873`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4873)
- [`Define/def.lua:2026`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2026)
