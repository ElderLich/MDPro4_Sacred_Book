# Card.IsLocation

## Signature

```lua
Card.IsLocation(Card c, int location) -> bool
```

## Description

Checks whether c is currently in location.
Cards treated as not being on the field return false for field locations, including during a Summon before it successfully reaches the Monster Zone.

## Parameters

- `c` `Card`
- `location` `int`

## Returns

- `bool`

## Source

- [`libcard.cpp:3668`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3668)
- [`Define/def.lua:1490`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1490)
