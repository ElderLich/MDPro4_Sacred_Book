# Auxiliary.FConditionFilterMix

## Signature

```lua
Auxiliary.FConditionFilterMix(Card c, Card fc, bool sub, bool notfusion, ... function) -> bool
```

## Description

Material filter used by mixed Fusion procedures. It checks whether c can be used as Fusion Material for fc and satisfies at least one required material function.

## Parameters

- `c` `Card`
- `fc` `Card`
- `sub` `bool`
- `notfusion` `bool`
- `...` `function`

## Returns

- `bool` - true if c is valid material and satisfies any required material function.

## Source

- [`Utilities/procedure.lua:943`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/procedure.lua#L943)

## Used By

The Standard card-script index contains no direct reference to `Auxiliary.FConditionFilterMix`.
