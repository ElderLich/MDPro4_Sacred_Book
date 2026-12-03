# Duel.IsDamageCalculated

## Signature

```lua
Duel.IsDamageCalculated() -> bool
```

## Description

Returns whether damage calculation has been performed in the current battle/damage-step state.
Use it with Duel.GetCurrentPhase in Damage Step conditions, especially for ATK/DEF-changing effects that stop being legal after damage calculation.

## Returns

- `bool` - true after damage calculation has been performed in the current battle timing.

## Source

- [`libduel.cpp:4960`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4960)
- [`Define/def.lua:2657`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2657)
