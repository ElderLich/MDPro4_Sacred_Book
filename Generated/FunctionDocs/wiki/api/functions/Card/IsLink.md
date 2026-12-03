# Card.IsLink

## Signature

```lua
Card.IsLink(Card c, int link1, [int link2], [... int]) -> bool
```

## Description

Checks whether c:GetLink() equals any supplied link value. Nil link arguments are skipped; non-Link cards compare as 0.

## Parameters

- `c` `Card`
- `link1` `int`
- `link2` `int` optional
- `...` `int` optional

## Returns

- `bool`

## Source

- [`libcard.cpp:3547`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3547)
- [`Define/def.lua:711`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L711)
