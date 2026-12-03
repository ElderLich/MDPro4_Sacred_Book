# Card.IsCanBeFusionMaterial

## Signature

```lua
Card.IsCanBeFusionMaterial(Card c, [Card|nil fc], [int summon_type]) -> bool
```

## Description

Checks whether c can be used as Fusion Material for fc and summon_type.
fc is optional and summon_type defaults to SUMMON_TYPE_FUSION. The binding has no ignore_mon argument; it delegates to the core Fusion Material legality checks.

## Parameters

- `c` `Card`
- `fc` `Card|nil` optional
- `summon_type` `int` optional - default: SUMMON_TYPE_FUSION

## Returns

- `bool`

## Source

- [`libcard.cpp:3697`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3697)
- [`Define/def.lua:1682`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1682)
