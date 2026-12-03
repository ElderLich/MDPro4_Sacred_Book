# Card.GetPreviousCardTypeOnField

## Signature

```lua
Card.GetPreviousCardTypeOnField(Card c) -> int
```

## Description

Returns the card-type bitmask saved in the previous on-field state, before the card moved. This is the previous GetCardType value, not the previous ordinary GetType value.

## Parameters

- `c` `Card`

## Returns

- `int`

## Source

- [`libcard.cpp:3501`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3501)
