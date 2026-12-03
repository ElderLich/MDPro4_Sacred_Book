# Duel.GetTributeCount

## Signature

```lua
Duel.GetTributeCount(Card c, [Group mg], [bool ex]) -> int
```

## Description

Returns the number of available Tribute candidates for target, optionally restricted to mg and extra handling.

## Parameters

- `c` `Card`
- `mg` `Group` optional
- `ex` `bool` optional - default: false

## Returns

- `int`

## Source

- [`libduel.cpp:4985`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4985)
- [`Define/def.lua:2855`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2855)
