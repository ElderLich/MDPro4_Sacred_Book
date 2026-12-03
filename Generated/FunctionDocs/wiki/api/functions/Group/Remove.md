# Group.Remove

## Signature

```lua
Group.Remove(Group g, function f, Card|nil ex, [... any]) -> void
```

## Description

Removes cards from mutable group g that satisfy f and are not ex, passing any extra arguments to f.

## Parameters

- `g` `Group`
- `f` `function`
- `ex` `Card|nil`
- `...` `any` optional

## Source

- [`libgroup.cpp:933`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libgroup.cpp#L933)
- [`Define/def.lua:4074`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L4074)
