# Duel.CheckReleaseGroup

## Signature

```lua
Duel.CheckReleaseGroup(int player, [function|nil f], int count, [Card|Group|nil ex], ... any) -> bool
```

## Description

Checks whether player can release at least count cards matching f, excluding ex.
Extra arguments after ex are passed to f after the Card argument. This helper uses REASON_COST.

## Parameters

- `player` `int`
- `f` `function|nil` optional
- `count` `int`
- `ex` `Card|Group|nil` optional
- `...` `any`

## Returns

- `bool`

## Source

- [`libduel.cpp:4980`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4980)
- [`Define/def.lua:2805`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2805)
