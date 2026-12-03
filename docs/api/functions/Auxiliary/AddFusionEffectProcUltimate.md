# Auxiliary.AddFusionEffectProcUltimate

## Signature

```lua
Auxiliary.AddFusionEffectProcUltimate(Card c, table params) -> Effect
```

## Description

Creates the configurable Fusion Summon activation effect described by params.
Missing material locations, material filters, material operations, Special Summon nocheck, and category fields are filled with the MDPro4 defaults. Unless params.reg is false, the effect is registered to c as an activation effect.
The generated effect checks Fusion Monsters in the Extra Deck, gathers and filters Fusion Materials, supports Chain Material fallback, selects materials, moves them with the configured operations, Special Summons with SUMMON_TYPE_FUSION, and completes the procedure.

## Parameters

- `c` `Card`
- `params` `table`

## Returns

- `Effect`

## Source

- [`Utilities/procedure.lua:1448`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/procedure.lua#L1448)

## Guided Examples

Learn how to use this function in context:

- [Fusion Procedure Guide](/learn/fusion-procedure)
- [Fusion Summon Choices](/learn/fusion-summon-choices)

## Used By

The Standard card-script index contains no direct reference to `Auxiliary.AddFusionEffectProcUltimate`.
