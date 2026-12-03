# Auxiliary.GetLinkMaterials

## Signature

```lua
Auxiliary.GetLinkMaterials(int tp, function|nil f, Card lc, Effect e) -> Group
```

## Description

Returns the available Link Materials for tp, including regular Monster Zone materials and cards allowed by extra Link Material effects.

## Parameters

- `tp` `int`
- `f` `function|nil`
- `lc` `Card`
- `e` `Effect`

## Returns

- `Group` - Available Link Materials.

## Source

- [`Utilities/procedure.lua:2158`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/procedure.lua#L2158)

## Guided Examples

Learn how to use this function in context:

- [Link Procedure Guide](/learn/link-procedure)

## Used By

The Standard card-script index contains no direct reference to `Auxiliary.GetLinkMaterials`.
