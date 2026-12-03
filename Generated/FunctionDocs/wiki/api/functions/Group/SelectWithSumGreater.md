# Group.SelectWithSumGreater

## Signature

```lua
Group.SelectWithSumGreater(Group g, int player, function f, int sum, ... any) -> Group
```

## Description

Lets player select a subset of g whose f-value sum reaches or exceeds sum according to the core's exact greater-sum selection rule; returns an empty Group if no valid subset exists.

## Parameters

- `g` `Group`
- `player` `int`
- `f` `function`
- `sum` `int`
- `...` `any`

## Returns

- `Group`

## Source

- [`libgroup.cpp:928`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libgroup.cpp#L928)
- [`Define/def.lua:4032`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L4032)
