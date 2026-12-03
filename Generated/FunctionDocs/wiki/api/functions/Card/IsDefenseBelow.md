# Card.IsDefenseBelow

## Signature

```lua
Card.IsDefenseBelow(Card c, int def) -> bool
```

## Description

Checks whether c has known current DEF less than or equal to def.
Link Monsters and non-monsters return false, and unknown or negative DEF also returns false.

## Parameters

- `c` `Card`
- `def` `int`

## Returns

- `bool`

## Source

- [`libcard.cpp:3678`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3678)
- [`Define/def.lua:1550`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1550)
