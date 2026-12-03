# Duel.AnnounceAttribute

## Signature

```lua
Duel.AnnounceAttribute(int player, int count, int available) -> int
```

## Description

Lets player declare count Attributes from the available Attribute bitmask and returns the selected Attribute bitmask.
available should be a bitwise combination of ATTRIBUTE_* constants.

## Parameters

- `player` `int`
- `count` `int`
- `available` `int`

## Returns

- `int` - Selected Attribute bitmask.

## Source

- [`libduel.cpp:5034`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5034)
- [`Define/def.lua:3245`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3245)
