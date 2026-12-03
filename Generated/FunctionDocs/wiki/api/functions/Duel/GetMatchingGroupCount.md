# Duel.GetMatchingGroupCount

## Signature

```lua
Duel.GetMatchingGroupCount([function|nil f], int player, int s, int o, [Card|Group|nil ex], ... any) -> int
```

## Description

Counts cards in the specified locations that satisfy filter f and are not excluded by ex.
Extra arguments after ex are passed to f after the card argument.

## Parameters

- `f` `function|nil` optional
- `player` `int`
- `s` `int`
- `o` `int`
- `ex` `Card|Group|nil` optional
- `...` `any`

## Returns

- `int`

## Source

- [`libduel.cpp:4974`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4974)
- [`Define/def.lua:2741`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2741)
