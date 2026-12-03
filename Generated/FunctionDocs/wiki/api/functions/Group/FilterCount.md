# Group.FilterCount

## Signature

```lua
Group.FilterCount(Group g, function f, [Card|Group|nil ex], ... any) -> int
```

## Description

Counts cards in g that satisfy f, excluding ex.
Extra arguments after ex are passed to f after the Card argument.

## Parameters

- `g` `Group`
- `f` `function`
- `ex` `Card|Group|nil` optional
- `...` `any`

## Returns

- `int`

## Source

- [`libgroup.cpp:918`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libgroup.cpp#L918)
- [`Define/def.lua:3925`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3925)
