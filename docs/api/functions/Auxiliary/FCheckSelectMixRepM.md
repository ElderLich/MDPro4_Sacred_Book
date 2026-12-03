# Auxiliary.FCheckSelectMixRepM

## Signature

```lua
Auxiliary.FCheckSelectMixRepM(Card c, int tp, ... any) -> bool
```

## Description

Recursive helper for mixed-repeat Fusion selection that requires the next candidate to be controlled by tp in the Monster Zone.

## Parameters

- `c` `Card`
- `tp` `int`
- `...` `any`

## Returns

- `bool` - true if c is a valid Monster Zone candidate and the selection can be completed.

## Source

- [`Utilities/procedure.lua:1179`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/procedure.lua#L1179)

## Used By

The Standard card-script index contains no direct reference to `Auxiliary.FCheckSelectMixRepM`.
