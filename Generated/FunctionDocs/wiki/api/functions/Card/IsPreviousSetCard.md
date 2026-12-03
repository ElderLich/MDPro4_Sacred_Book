# Card.IsPreviousSetCard

## Signature

```lua
Card.IsPreviousSetCard(Card c, int setcode1, [int setcode2], [... int]) -> bool
```

## Description

Checks whether c's previous card-code or added previous set-code data matches any supplied setcode value.
Nil setcode arguments are skipped. This uses the previous state recorded before the last relevant field or position update, not c's current Set membership.

## Parameters

- `c` `Card`
- `setcode1` `int`
- `setcode2` `int` optional
- `...` `int` optional

## Returns

- `bool`

## Source

- [`libcard.cpp:3448`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3448)
- [`Define/def.lua:153`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L153)
