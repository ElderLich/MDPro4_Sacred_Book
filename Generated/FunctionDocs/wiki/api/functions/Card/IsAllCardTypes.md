# Card.IsAllCardTypes

## Signature

```lua
Card.IsAllCardTypes(Card c, int type) -> bool
```

## Description

Returns true if every bit in type is present in c:GetCardType(). A zero mask matches.

## Parameters

- `c` `Card`
- `type` `int` - TYPE_* bitmask.

## Returns

- `bool`

## Source

- [`libcard.cpp:3537`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3537)
- [`Define/def.lua:663`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L663)
