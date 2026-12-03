# Auxiliary.RegisterSynchroMaterialRequire

## Signature

```lua
Auxiliary.RegisterSynchroMaterialRequire(Card c, int tp, function f, int reset) -> void
```

## Description

Restricts tp's Extra Deck summons to Synchro Summons until reset. Each Synchro Material group must include a monster matching f. For core-managed Synchro procedures the Tuner must match.

## Parameters

- `c` `Card`
- `tp` `int`
- `f` `function` - Predicate receiving one candidate material.
- `reset` `int` - Reset mask for all three registered effects.

## Source

- [`Utilities/procedure.lua:2291`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/procedure.lua#L2291)
