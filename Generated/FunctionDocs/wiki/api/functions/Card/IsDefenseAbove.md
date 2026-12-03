# Card.IsDefenseAbove

## Signature

```lua
Card.IsDefenseAbove(Card c, int def) -> bool
```

## Description

Checks whether c has current DEF greater than or equal to def.
Link Monsters and cards that are not monsters or currently treated as monsters return false.

## Parameters

- `c` `Card`
- `def` `int`

## Returns

- `bool`

## Source

- [`libcard.cpp:3679`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3679)
- [`Define/def.lua:1556`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1556)
