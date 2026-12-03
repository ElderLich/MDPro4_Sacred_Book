# Card.IsRelateToBattle

## Signature

```lua
Card.IsRelateToBattle(Card c) -> bool
```

## Description

Checks whether c is still related to the current battle, usually during the Damage Step or shortly after damage calculation.

## Parameters

- `c` `Card`

## Returns

- `bool`

## Source

- [`libcard.cpp:3623`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3623)
- [`Define/def.lua:1197`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1197)
