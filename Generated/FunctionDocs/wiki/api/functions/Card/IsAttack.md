# Card.IsAttack

## Signature

```lua
Card.IsAttack(Card c, int atk1, [int atk2], [... int]) -> bool
```

## Description

Checks whether c is a monster or currently treated as one, and whether its current ATK equals any supplied atk value.
Nil atk arguments are skipped. Non-monsters that are not treated as monsters return false.

## Parameters

- `c` `Card`
- `atk1` `int`
- `atk2` `int` optional
- `...` `int` optional

## Returns

- `bool`

## Source

- [`libcard.cpp:3548`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3548)
- [`Define/def.lua:719`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L719)
