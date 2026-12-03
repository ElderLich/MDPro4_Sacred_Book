# Group.GetBinClassCount

## Signature

```lua
Group.GetBinClassCount(Group g, function f, ... any) -> int
```

## Description

Calls f for each card in g, ORs the returned integer values together, and returns the number of set bits in the result.

## Parameters

- `g` `Group`
- `f` `function`
- `...` `any`

## Returns

- `int`

## Source

- [`libgroup.cpp:939`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libgroup.cpp#L939)
- [`Define/def.lua:4112`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L4112)

## Used By

The Standard card-script index contains no direct reference to `Group.GetBinClassCount`.
