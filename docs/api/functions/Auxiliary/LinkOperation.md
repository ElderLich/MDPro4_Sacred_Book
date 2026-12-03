# Auxiliary.LinkOperation

## Signature

```lua
Auxiliary.LinkOperation(function|nil f, int minct, int maxct, function|nil gf) -> function
```

## Description

Returns the operation function for Link Summon procedures.
The returned function reads the selected group from the effect label object, records it with Card.SetMaterial, consumes valid extra-material count limits, sends the materials to the GY with REASON_MATERIAL+REASON_LINK, and deletes the kept-alive group.

## Parameters

- `f` `function|nil`
- `minct` `int`
- `maxct` `int`
- `gf` `function|nil`

## Returns

- `function` - Operation function for a Link Summon procedure.

## Source

- [`Utilities/procedure.lua:2258`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/procedure.lua#L2258)

## Guided Examples

Learn how to use this function in context:

- [Link Procedure Guide](/learn/link-procedure)

## Used By

The Standard card-script index contains no direct reference to `Auxiliary.LinkOperation`.
