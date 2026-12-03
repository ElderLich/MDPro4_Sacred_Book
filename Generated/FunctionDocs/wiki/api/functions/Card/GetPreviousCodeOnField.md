# Card.GetPreviousCodeOnField

## Signature

```lua
Card.GetPreviousCodeOnField(Card c) -> int,int|nil
```

## Description

Returns the card code recorded for c's previous on-field state.
If the previous state had a second code, that code is returned as a second value.

## Parameters

- `c` `Card`

## Returns

- `int`
- `int|nil` - Second previous code, when present.

## Source

- [`libcard.cpp:3500`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3500)
- [`Define/def.lua:434`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L434)
