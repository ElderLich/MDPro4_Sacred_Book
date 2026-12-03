# Group.CheckWithSumEqual

## Signature

```lua
Group.CheckWithSumEqual(Group g, function f, int acc, int min, int max, [... any]) -> bool
```

## Description

Checks whether a subset of g, including any must-select cards, can make the f-sum exactly acc using between min and max cards.

## Parameters

- `g` `Group`
- `f` `function`
- `acc` `int`
- `min` `int`
- `max` `int`
- `...` `any` optional

## Returns

- `bool`

## Source

- [`libgroup.cpp:925`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libgroup.cpp#L925)
- [`Define/def.lua:3999`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3999)
