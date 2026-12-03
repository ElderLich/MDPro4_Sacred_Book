# Card.IsRelateToEffect

## Signature

```lua
Card.IsRelateToEffect(Card c, Effect e) -> bool
```

## Description

Checks whether c is still related to effect e.
When an effect enters the Chain, its handler and cards selected with Duel.SetTargetCard or Duel.SelectTarget are related to that effect. That relation is normally lost once the card leaves its expected place.

## Parameters

- `c` `Card` - Card whose relation is checked.
- `e` `Effect` - Effect relation to test against.

## Returns

- `bool` - True if c still has relation to e.

## Source

- [`libcard.cpp:3620`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3620)
- [`Define/def.lua:1176`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1176)
