# Card.RemoveOverlayCard

## Signature

```lua
Card.RemoveOverlayCard(Card c, int player, int min, int max, int reason) -> int
```

## Description

Lets player remove between min and max Xyz Materials from c for reason and returns the number actually removed.
The core also offers applicable EFFECT_OVERLAY_REMOVE_REPLACE effects before selecting materials.

## Parameters

- `c` `Card`
- `player` `int`
- `min` `int`
- `max` `int`
- `reason` `int`

## Returns

- `int` - Number of Xyz Materials actually removed.

## Source

- [`libcard.cpp:3586`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3586)
- [`Define/def.lua:945`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L945)
