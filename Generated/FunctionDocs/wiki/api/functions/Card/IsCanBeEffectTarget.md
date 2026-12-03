# Card.IsCanBeEffectTarget

## Signature

```lua
Card.IsCanBeEffectTarget(Card c, [Effect e]) -> bool
```

## Description

Checks whether c can be targeted by e, or by the current reason effect when e is omitted.

## Parameters

- `c` `Card`
- `e` `Effect` optional

## Returns

- `bool`

## Source

- [`libcard.cpp:3706`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3706)
- [`Define/def.lua:1744`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1744)
