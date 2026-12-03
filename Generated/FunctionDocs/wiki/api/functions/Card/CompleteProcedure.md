# Card.CompleteProcedure

## Signature

```lua
Card.CompleteProcedure(Card c) -> void
```

## Description

Marks c as having completed its proper Summon procedure.
Use this after a resolving effect successfully performs a proper Summon for a revive-limit monster, such as an effect-driven Ritual, Fusion, Synchro, Xyz, Link, or Special Summon-only procedure.
Do not call this for ordinary revive effects. Normal rule procedures registered with EFFECT_SPSUMMON_PROC are completed by the core after the procedure succeeds.

## Parameters

- `c` `Card` - Card whose proper Summon status is being completed.

## Source

- [`libcard.cpp:3627`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3627)
- [`Define/def.lua:1225`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1225)
