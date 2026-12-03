# Duel.SetTargetCard

## Signature

```lua
Duel.SetTargetCard(Card|Group targets) -> void
```

## Description

Stores targets as the target cards for the currently handled Chain.
For non-continuous effects, the core creates Chain relations for those cards and sends the become-target message when the effect has EFFECT_FLAG_CARD_TARGET.
This records broad operation targets; it does not by itself check whether the cards are legal effect targets.

## Parameters

- `targets` `Card|Group` - Card or Group to record as current Chain target cards.

## Source

- [`libduel.cpp:5008`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5008)
- [`Define/def.lua:3038`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3038)
