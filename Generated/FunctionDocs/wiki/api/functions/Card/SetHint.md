# Card.SetHint

## Signature

```lua
Card.SetHint(Card c, int type, int value) -> void
```

## Description

Sends a client card-hint message for c with hint type and value; types at or above CHINT_DESC_ADD are ignored.

## Parameters

- `c` `Card`
- `type` `int`
- `value` `int`

## Source

- [`libcard.cpp:3713`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3713)
- [`Define/def.lua:1799`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1799)
