# Card.EnableReviveLimit

## Signature

```lua
Card.EnableReviveLimit(Card c) -> void
```

## Description

Marks c as needing to be properly Summoned before ordinary Special Summon effects can bring it back from public locations.
The core registers an EFFECT_REVIVE_LIMIT effect on c. Pair this with the card's proper Summon procedure or with an effect that calls CompleteProcedure after a successful proper Summon.
Local core handling clears the completed-procedure status when the card moves to the hand or Deck.

## Parameters

- `c` `Card` - Card that should require a proper Summon before ordinary revive effects can Special Summon it.

## Source

- [`libcard.cpp:3626`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3626)
- [`Define/def.lua:1220`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1220)
