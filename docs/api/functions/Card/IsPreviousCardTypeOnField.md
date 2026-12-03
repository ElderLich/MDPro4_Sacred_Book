# Card.IsPreviousCardTypeOnField

## Signature

```lua
Card.IsPreviousCardTypeOnField(Card c, int type) -> bool
```

## Description

Returns true if at least one requested TYPE_* bit is present in the previous on-field card-type snapshot.

## Parameters

- `c` `Card`
- `type` `int` - TYPE_* bitmask.

## Returns

- `bool`

## Source

- [`libcard.cpp:3538`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3538)

## Guided Examples

Learn how to use this function in context:

- [Applying the October 2026 Engine and Script Changes](/learn/engine-updates)

## Used By

The Standard card-script index contains no direct reference to `Card.IsPreviousCardTypeOnField`.
