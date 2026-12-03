# Card.CopyEffect

## Signature

```lua
Card.CopyEffect(Card c, int code, int reset, [int count]) -> int
```

## Description

Copies the initial_effect of card code onto c and returns the generated copy id, or -1 if code belongs to a Normal Monster.
reset defaults to RESETS_STANDARD when 0. count defaults to 1; phase resets without a turn side are normalized to both players' turns. If c is a non-Effect Monster, the core also adds TYPE_EFFECT for the same reset.

## Parameters

- `c` `Card`
- `code` `int`
- `reset` `int`
- `count` `int` optional - default: 1

## Returns

- `int`

## Source

- [`libcard.cpp:3624`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3624)
- [`Define/def.lua:1206`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1206)
