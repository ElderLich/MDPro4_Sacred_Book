# Card.ReplaceEffect

## Signature

```lua
Card.ReplaceEffect(Card c, int code, int reset, [int count]) -> int
```

## Description

Replaces c's effects with the effects of card code under the given reset flags and returns the replacement id.
count defaults to 1; phase resets automatically include both players' turns when no turn side is specified.

## Parameters

- `c` `Card`
- `code` `int`
- `reset` `int`
- `count` `int` optional - default: 1

## Returns

- `int`

## Source

- [`libcard.cpp:3625`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3625)
- [`Define/def.lua:1215`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1215)
