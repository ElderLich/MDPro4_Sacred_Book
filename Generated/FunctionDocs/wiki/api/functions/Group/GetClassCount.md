# Group.GetClassCount

## Signature

```lua
Group.GetClassCount(Group g, function f, ... any) -> int
```

## Description

Counts distinct classes among cards in g according to f. Cards with the same return value from f count as the same class; extra arguments are passed to f.

## Parameters

- `g` `Group`
- `f` `function`
- `...` `any`

## Returns

- `int`

## Source

- [`libgroup.cpp:932`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libgroup.cpp#L932)
- [`Define/def.lua:4067`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L4067)
