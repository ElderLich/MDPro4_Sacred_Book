# Card.IsCardType

## Signature

```lua
Card.IsCardType(Card c, int type) -> bool
```

## Description

Returns true if at least one bit in type is present in c:GetCardType(). Use IsAllCardTypes when every requested bit must match.

## Parameters

- `c` `Card`
- `type` `int` - TYPE_* bitmask.

## Returns

- `bool`

## Source

- [`libcard.cpp:3536`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3536)
- [`Define/def.lua:657`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L657)
