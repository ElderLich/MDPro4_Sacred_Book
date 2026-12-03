# Card.IsFusionCode

## Signature

```lua
Card.IsFusionCode(Card c, int code1, [int code2], [... int]) -> bool
```

## Description

Checks whether c can be treated as any supplied code while used as Fusion Material.
The core includes c's current code, second code, and EFFECT_ADD_FUSION_CODE values. If no Fusion-only code additions apply, or material-code checks are disabled, it falls back to Card.IsCode.

## Parameters

- `c` `Card`
- `code1` `int`
- `code2` `int` optional
- `...` `int` optional

## Returns

- `bool`

## Source

- [`libcard.cpp:3444`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3444)
- [`Define/def.lua:128`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L128)
