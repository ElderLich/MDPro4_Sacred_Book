# Card.IsFusionAttribute

## Signature

```lua
Card.IsFusionAttribute(Card c, int attribute, [int player]) -> bool
```

## Description

Checks whether c's Attribute while used as Fusion Material contains attribute.
player defaults to the current reason player. The core uses c:GetFusionAttribute(player), so Fusion Material Attribute-changing effects are included.

## Parameters

- `c` `Card`
- `attribute` `int`
- `player` `int` optional - default: current reason player

## Returns

- `bool`

## Source

- [`libcard.cpp:3553`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3553)
- [`Define/def.lua:753`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L753)
