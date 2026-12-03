# Auxiliary.ContactFusionMaterialFilter

## Signature

```lua
Auxiliary.ContactFusionMaterialFilter(Card c, Card fc, [function|nil filter]) -> bool
```

## Description

Material filter for Contact Fusion procedures. The card must be usable as Fusion Material for fc and must satisfy filter when one is provided.

## Parameters

- `c` `Card`
- `fc` `Card`
- `filter` `function|nil` optional

## Returns

- `bool` - true if c is valid Contact Fusion material for fc.

## Source

- [`Utilities/procedure.lua:1697`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/procedure.lua#L1697)

## Used By

The Standard card-script index contains no direct reference to `Auxiliary.ContactFusionMaterialFilter`.
