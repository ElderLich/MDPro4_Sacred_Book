# Card.IsAttackable

## Signature

```lua
Card.IsAttackable(Card c) -> bool
```

## Description

Checks whether c currently satisfies the core's basic attack-capable conditions.
The card must be face-up Attack Position, or face-up Defense Position with EFFECT_DEFENSE_ATTACK, and it must not be forbidden, unable to attack, attack-disabled, or under a skipped Battle Phase. This does not check attack-announcement costs.

## Parameters

- `c` `Card`

## Returns

- `bool`

## Source

- [`libcard.cpp:3656`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3656)
- [`Define/def.lua:1418`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1418)
