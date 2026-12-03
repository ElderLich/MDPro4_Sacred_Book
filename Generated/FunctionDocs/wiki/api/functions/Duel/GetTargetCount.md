# Duel.GetTargetCount

## Signature

```lua
Duel.GetTargetCount(function|nil filter, int player, int location1, int location2, Card|Group|nil exception, [... any]) -> int
```

## Description

Counts cards matching filter in the given field locations that can be used as effect targets, excluding exception when supplied.

## Parameters

- `filter` `function|nil`
- `player` `int`
- `location1` `int`
- `location2` `int`
- `exception` `Card|Group|nil`
- `...` `any` optional

## Returns

- `int`

## Source

- [`libduel.cpp:4988`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4988)
- [`Define/def.lua:2885`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2885)
