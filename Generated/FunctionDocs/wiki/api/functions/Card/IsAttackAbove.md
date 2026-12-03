# Card.IsAttackAbove

## Signature

```lua
Card.IsAttackAbove(Card c, int atk) -> bool
```

## Description

Checks whether c is a monster or currently treated as one, and whether its current ATK is at least atk.
Unlike Card.IsAttackBelow, this core does not add a separate guard for unknown ATK before comparing.

## Parameters

- `c` `Card` - Card whose current ATK is checked.
- `atk` `int` - Minimum ATK value accepted by the check.

## Returns

- `bool` - True if c is a monster or treated as one and its current ATK is at least atk.

## Source

- [`libcard.cpp:3677`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3677)
- [`Define/def.lua:1544`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1544)
