# Card.GetAttackableTarget

## Signature

```lua
Card.GetAttackableTarget(Card c) -> Group,bool
```

## Description

Returns the Group of cards c can attack and a boolean indicating whether c can attack directly.

## Parameters

- `c` `Card`

## Returns

- `Group` - Attackable monsters.
- `bool` - Whether c can attack directly.

## Source

- [`libcard.cpp:3712`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3712)
- [`Define/def.lua:1786`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1786)
