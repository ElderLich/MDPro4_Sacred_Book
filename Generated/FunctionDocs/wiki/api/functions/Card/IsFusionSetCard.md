# Card.IsFusionSetCard

## Signature

```lua
Card.IsFusionSetCard(Card c, ... int) -> bool
```

## Description

Checks whether c can be treated as belonging to any supplied set code while used as Fusion Material.
nil set-code arguments are ignored.

## Parameters

- `c` `Card`
- `...` `int`

## Returns

- `bool`

## Source

- [`libcard.cpp:3449`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3449)
- [`Define/def.lua:159`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L159)
