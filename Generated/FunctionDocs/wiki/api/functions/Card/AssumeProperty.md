# Card.AssumeProperty

## Signature

```lua
Card.AssumeProperty(Card c, int assume_type, int assume_value) -> void
```

## Description

Temporarily assumes one property of c for core checks.
assume_type is one of ASSUME_CODE, ASSUME_TYPE, ASSUME_LEVEL, ASSUME_RANK, ASSUME_ATTRIBUTE, ASSUME_RACE, ASSUME_ATTACK, or ASSUME_DEFENSE.

## Parameters

- `c` `Card`
- `assume_type` `int`
- `assume_value` `int`

## Source

- [`libcard.cpp:3718`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3718)
- [`Define/def.lua:1832`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1832)
