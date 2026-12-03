# Group.GetSum

## Signature

```lua
Group.GetSum(Group g, function f, ... any) -> int
```

## Description

Calls f for each card in g, forwards any extra arguments, and returns the sum of the integer values produced.

## Parameters

- `g` `Group`
- `f` `function`
- `...` `any`

## Returns

- `int`

## Source

- [`libgroup.cpp:931`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libgroup.cpp#L931)
- [`Define/def.lua:4059`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L4059)
