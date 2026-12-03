# Duel.ChangeAttackTarget

## Signature

```lua
Duel.ChangeAttackTarget(Card|nil target) -> bool
```

## Description

Changes the current attack target to target, or to a direct attack when target is nil, and returns whether the change succeeded.
The current attacker must exist, be able to attack, and not have its attack canceled. A card target must be one of the current legal attack targets; direct attack requires that the attacker is not forbidden from attacking directly.

## Parameters

- `target` `Card|nil`

## Returns

- `bool`

## Source

- [`libduel.cpp:4924`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4924)
- [`Define/def.lua:2418`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2418)
