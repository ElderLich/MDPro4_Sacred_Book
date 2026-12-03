# Card.IsDefense

## Signature

```lua
Card.IsDefense(Card c, int def1, [int def2], [... int]) -> bool
```

## Description

Checks whether c is not a Link Monster, is a monster or currently treated as one, and has current DEF equal to any supplied def value.
Nil def arguments are skipped. Unlike the old imported text, the binding does not explicitly require c to be in the Monster Zone.

## Parameters

- `c` `Card`
- `def1` `int`
- `def2` `int` optional
- `...` `int` optional

## Returns

- `bool`

## Source

- [`libcard.cpp:3549`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3549)
- [`Define/def.lua:727`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L727)
