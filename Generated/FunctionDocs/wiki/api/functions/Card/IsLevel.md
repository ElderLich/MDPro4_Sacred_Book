# Card.IsLevel

## Signature

```lua
Card.IsLevel(Card c, int level1, [int level2], [... int]) -> bool
```

## Description

Checks whether c's current Level equals any supplied level value.
nil level arguments are ignored.

## Parameters

- `c` `Card`
- `level1` `int`
- `level2` `int` optional
- `...` `int` optional

## Returns

- `bool`

## Source

- [`libcard.cpp:3545`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3545)
- [`Define/def.lua:695`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L695)
