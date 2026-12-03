# Card.GetAttribute

## Signature

```lua
Card.GetAttribute(Card c) -> int
```

## Description

Returns c's current Attribute bitmask.
Cards treated as having multiple Attributes can return a bitwise combination of ATTRIBUTE_* values.

## Parameters

- `c` `Card`

## Returns

- `int`

## Source

- [`libcard.cpp:3485`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3485)
- [`Define/def.lua:350`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L350)
