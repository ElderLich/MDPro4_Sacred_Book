# Card.IsCanBeRitualMaterial

## Signature

```lua
Card.IsCanBeRitualMaterial(Card c, [Card|nil sc]) -> bool
```

## Description

Checks whether c can be used as Ritual Material for sc.
Ritual scripts usually call this after choosing the Ritual Monster, filtering Duel.GetRitualMaterial's result with Card.IsCanBeRitualMaterial so monster-specific material restrictions are respected.
Pass nil for sc only when checking the generic material pool before a specific Ritual Monster is known.

## Parameters

- `c` `Card`
- `sc` `Card|nil` optional

## Returns

- `bool`

## Source

- [`libcard.cpp:3699`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3699)
- [`Define/def.lua:1695`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1695)
