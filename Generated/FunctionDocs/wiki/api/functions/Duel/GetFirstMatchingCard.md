# Duel.GetFirstMatchingCard

## Signature

```lua
Duel.GetFirstMatchingCard([function|nil f], int player, int s, int o, [Card|Group|nil ex], [... any]) -> Card|nil
```

## Description

Returns the first card in the specified locations that satisfies f and is not excluded by ex.
f may be nil. ex may be a Card, a Group, or nil, and extra arguments after ex are passed to f. Returns nil when no matching card is found.

## Parameters

- `f` `function|nil` optional
- `player` `int`
- `s` `int`
- `o` `int`
- `ex` `Card|Group|nil` optional
- `...` `any` optional

## Returns

- `Card|nil`

## Source

- [`libduel.cpp:4975`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4975)
- [`Define/def.lua:2753`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2753)
