# Card.GetCardType

## Signature

```lua
Card.GetCardType(Card c) -> int
```

## Description

Returns the card-type bitmask after EFFECT_ADD_CARD_TYPE, EFFECT_REMOVE_CARD_TYPE and EFFECT_CHANGE_CARD_TYPE are applied to the printed type. Unlike GetType, it does not apply ordinary EFFECT_*_TYPE modifiers or the Pendulum Zone conversion.

## Parameters

- `c` `Card`

## Returns

- `int` - Card-type bitmask; test with TYPE_* constants.

## Source

- [`libcard.cpp:3452`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3452)
- [`Define/def.lua:651`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L651)

## Guided Examples

Learn how to use this function in context:

- [Applying the October 2026 Engine and Script Changes](/learn/engine-updates)

## Used By

The Standard card-script index contains no direct reference to `Card.GetCardType`.
