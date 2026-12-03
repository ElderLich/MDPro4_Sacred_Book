# Auxiliary.FCheckMix

## Signature

```lua
Auxiliary.FCheckMix(Card c, Group mg, Group sg, Card fc, bool sub, function fun1, [function|nil fun2], ... function) -> bool
```

## Description

Recursive mixed Fusion Material checker. It tests one required material function at a time, tracks selected materials in sg, and consumes the substitute-material allowance when needed.

## Parameters

- `c` `Card`
- `mg` `Group`
- `sg` `Group`
- `fc` `Card`
- `sub` `bool`
- `fun1` `function`
- `fun2` `function|nil` optional
- `...` `function`

## Returns

- `bool` - true if the remaining mixed Fusion Material functions can be satisfied.

## Source

- [`Utilities/procedure.lua:951`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/procedure.lua#L951)

## Used By

The Standard card-script index contains no direct reference to `Auxiliary.FCheckMix`.
