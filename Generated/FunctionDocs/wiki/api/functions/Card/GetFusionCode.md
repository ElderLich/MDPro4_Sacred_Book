# Card.GetFusionCode

## Signature

```lua
Card.GetFusionCode(Card c) -> int,...?
```

## Description

Returns c's Fusion Material codes: current code, second code when present, then EFFECT_ADD_FUSION_CODE values.
When the core is checking with not_material set, only the current and second codes are returned.

## Parameters

- `c` `Card`

## Returns

- `int` - Current code.
- `...?` - Additional Fusion Material code values, if any.

## Source

- [`libcard.cpp:3442`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3442)
- [`Define/def.lua:114`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L114)
