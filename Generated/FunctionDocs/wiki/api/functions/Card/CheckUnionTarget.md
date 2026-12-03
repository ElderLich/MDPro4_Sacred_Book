# Card.CheckUnionTarget

## Signature

```lua
Card.CheckUnionTarget(Card c, Card target) -> bool
```

## Description

Checks whether target is a valid Union equip target for c under EFFECT_UNION_LIMIT.
The core also enforces new/old Union count compatibility between c and target.

## Parameters

- `c` `Card`
- `target` `Card`

## Returns

- `bool`

## Source

- [`libcard.cpp:3580`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3580)
- [`Define/def.lua:907`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L907)
