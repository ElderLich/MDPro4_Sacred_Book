# Duel.XyzSummon

## Signature

```lua
Duel.XyzSummon(int player, Card c, [Group|nil materials], [int minc], [int maxc]) -> void
```

## Description

Performs a rule Xyz Summon for player and c using an optional material group and min/max constraints.
Use this in effect operations after checking Card.IsXyzSummonable. The selected Xyz Monster's registered procedure still controls final material legality and overlaying.
The core rejects this during the Damage Step, yields while the summon is processed, and returns no Lua value.

## Parameters

- `player` `int` - Player performing the Xyz Summon.
- `c` `Card` - Xyz Monster to Summon.
- `materials` `Group|nil` optional - Optional material group supplied by the effect.
- `minc` `int` optional - Optional minimum material count override. Defaults to 0.
- `maxc` `int` optional - Optional maximum material count override. Defaults to 0.

## Source

- [`libduel.cpp:4872`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4872)
- [`Define/def.lua:2017`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2017)
