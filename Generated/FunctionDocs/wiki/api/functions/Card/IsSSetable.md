# Card.IsSSetable

## Signature

```lua
Card.IsSSetable(Card c, [bool ignore_field]) -> bool
```

## Description

Checks whether c can be Set in a Spell & Trap Zone. If ignore_field is true, available zone checks are ignored.

## Parameters

- `c` `Card`
- `ignore_field` `bool` optional - default: false

## Returns

- `bool`

## Source

- [`libcard.cpp:3639`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3639)
- [`Define/def.lua:1314`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1314)
