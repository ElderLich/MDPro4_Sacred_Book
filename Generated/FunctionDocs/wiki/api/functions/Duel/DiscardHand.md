# Duel.DiscardHand

## Signature

```lua
Duel.DiscardHand(int player, [function|nil f], int min, int max, int reason, [Card|Group|nil ex], ... any) -> int
```

## Description

Lets player choose and discard min to max matching cards from their hand for reason, then returns the number discarded.
Cards in ex are excluded. Extra arguments after ex are passed to filter f.

## Parameters

- `player` `int`
- `f` `function|nil` optional
- `min` `int`
- `max` `int`
- `reason` `int`
- `ex` `Card|Group|nil` optional
- `...` `any`

## Returns

- `int`

## Source

- [`libduel.cpp:4915`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4915)
- [`Define/def.lua:2371`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2371)
