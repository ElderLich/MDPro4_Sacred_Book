# Card.GetLinkCode

## Signature

```lua
Card.GetLinkCode(Card c) -> int,...?
```

## Description

Returns c's Link Material codes: current code, second code when present, then EFFECT_ADD_LINK_CODE values.

## Parameters

- `c` `Card`

## Returns

- `int` - Current code.
- `...?` - Additional Link Material code values, if any.

## Source

- [`libcard.cpp:3443`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3443)
- [`Define/def.lua:121`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L121)
