# Auxiliary.EquipSpellTarget

## Signature

```lua
Auxiliary.EquipSpellTarget(bool is_self, bool is_opponent, function filter, any eqlimit) -> void
```

## Description

Returns the shared Equip Spell target function. is_self and is_opponent choose which Monster Zones can be targeted, filter selects a valid target, and eqlimit is rechecked for chained target changes and resolution.
The callback selects an official target and announces CATEGORY_EQUIP for the Equip Card.

## How To Use It

This helper builds the target callback used by `Auxiliary.AddEquipSpellEffect`.

`is_self` and `is_opponent` choose which Monster Zones can be targeted. The target filter chooses the face-up monster, and `eqlimit` is checked for target changes.

The generated target callback calls `Duel.SelectTarget` and announces `CATEGORY_EQUIP` with `Duel.SetOperationInfo`.

## Related Functions

- [Auxiliary.AddEquipSpellEffect](/api/functions/Auxiliary/AddEquipSpellEffect)
- [Duel.SelectTarget](/api/functions/Duel/SelectTarget)
- [Duel.SetOperationInfo](/api/functions/Duel/SetOperationInfo)

## Parameters

- `is_self` `bool`
- `is_opponent` `bool`
- `filter` `function`
- `eqlimit` `any`

## Source

- [`Utilities/utility.lua:1914`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/utility.lua#L1914)

## Used By

The Standard card-script index contains no direct reference to `Auxiliary.EquipSpellTarget`.
