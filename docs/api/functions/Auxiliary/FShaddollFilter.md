# Auxiliary.FShaddollFilter

## Signature

```lua
Auxiliary.FShaddollFilter(Card c, Card fc, int attr) -> bool
```

## Description

Standard Shaddoll Fusion Material filter. The card must be either a Shaddoll monster or match the required Attribute, be usable as Fusion Material, and not be blocked by effect 6205579.

## Parameters

- `c` `Card`
- `fc` `Card`
- `attr` `int`

## Returns

- `bool` - true if c is valid Shaddoll Fusion Material.

## Source

- [`Utilities/procedure.lua:1346`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/procedure.lua#L1346)

## Used By

The Standard card-script index contains no direct reference to `Auxiliary.FShaddollFilter`.
