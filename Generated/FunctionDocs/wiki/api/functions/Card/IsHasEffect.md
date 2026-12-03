# Card.IsHasEffect

## Signature

```lua
Card.IsHasEffect(Card c, int code, [int player]) -> Effect|nil,... Effect
```

## Description

Returns the effects currently affecting c with effect code code, or nil if none match.
When player is supplied, only effects whose count limit can still be used by that player are returned. Multiple matching effects are returned as multiple Lua return values.

## Parameters

- `c` `Card`
- `code` `int`
- `player` `int` optional

## Returns

- `Effect|nil`
- `... Effect` - Additional matching effects, if any.

## Source

- [`libcard.cpp:3607`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3607)
- [`Define/def.lua:1084`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1084)
