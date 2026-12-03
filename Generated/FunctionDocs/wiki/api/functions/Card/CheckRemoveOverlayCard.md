# Card.CheckRemoveOverlayCard

## Signature

```lua
Card.CheckRemoveOverlayCard(Card c, int player, int count, int reason) -> bool
```

## Description

Checks whether player can remove at least count Xyz Materials from c for reason.
Replacement effects with EFFECT_OVERLAY_REMOVE_REPLACE can make this return true even when c itself has too few materials.

## Parameters

- `c` `Card`
- `player` `int`
- `count` `int`
- `reason` `int`

## Returns

- `bool`

## Source

- [`libcard.cpp:3585`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3585)
- [`Define/def.lua:936`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L936)
