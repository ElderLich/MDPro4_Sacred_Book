# Duel.SetFusionMaterial

## Signature

```lua
Duel.SetFusionMaterial(Group g) -> void
```

## Description

Replaces the core's current Fusion Material set with the cards in g.
Fusion Material procedure operations use this after selecting a legal group so the later Fusion Summon operation can read the selected materials.
This function records the selection only; it does not move the materials or return a value.

## Parameters

- `g` `Group`

## Source

- [`libduel.cpp:4994`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4994)
- [`Define/def.lua:2937`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2937)
