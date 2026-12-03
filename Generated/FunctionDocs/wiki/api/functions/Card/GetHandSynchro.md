# Card.GetHandSynchro

## Signature

```lua
Card.GetHandSynchro(Card c) -> Effect|nil,function|nil,int|nil,int|nil
```

## Description

Returns the hand-Synchro enabling effect on c, its target function, and the min/max hand-material counts.
Only Monster Zone cards are checked. EFFECT_HAND_SYNCHRO has priority, then EFFECT_TUNER_MATERIAL_LIMIT with LOCATION_HAND.

## Parameters

- `c` `Card`

## Returns

- `Effect|nil` - Hand Synchro enabling effect.
- `function|nil` - Effect target function.
- `int|nil` - Minimum hand-material count.
- `int|nil` - Maximum hand-material count.

## Source

- [`libcard.cpp:3605`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3605)
- [`Define/def.lua:1065`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1065)
