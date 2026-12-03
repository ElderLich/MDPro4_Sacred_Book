# Card.IsCanChangePosition

## Signature

```lua
Card.IsCanChangePosition(Card c) -> bool
```

## Description

Checks the core's effect-specific position-change capability for c.
In this MDPro4/YGOPro core, that helper returns false for Link Monsters and true for other cards; it does not perform the broader manual battle-position-change checks.

## Parameters

- `c` `Card`

## Returns

- `bool`

## Source

- [`libcard.cpp:3691`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3691)
- [`Define/def.lua:1632`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1632)
