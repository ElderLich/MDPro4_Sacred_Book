# Auxiliary.SynMixFilter2

## Signature

```lua
Auxiliary.SynMixFilter2(Card c, function|nil f2, function|nil f3, function|nil f4, int minc, int maxc, Card syncard, Group mg, Card|nil smat, Card c1, function|nil gc, bool mgchk, bool goalchk) -> bool
```

## Description

Second fixed-material candidate filter for mixed Synchro procedures, or the transition into the variable material slot when no second filter is required.

## Parameters

- `c` `Card`
- `f2` `function|nil`
- `f3` `function|nil`
- `f4` `function|nil`
- `minc` `int`
- `maxc` `int`
- `syncard` `Card`
- `mg` `Group`
- `smat` `Card|nil`
- `c1` `Card`
- `gc` `function|nil`
- `mgchk` `bool`
- `goalchk` `bool`

## Returns

- `bool` - true if c can fill the second fixed material slot or advance selection.

## Source

- [`Utilities/procedure.lua:322`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/procedure.lua#L322)

## Used By

The Standard card-script index contains no direct reference to `Auxiliary.SynMixFilter2`.
