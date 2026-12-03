# Group.SearchCard

## Signature

```lua
Group.SearchCard(Group g, function f, ... any) -> Card|nil
```

## Description

Returns the first card in g that satisfies f with any extra arguments, or nil if none does.

## Parameters

- `g` `Group`
- `f` `function`
- `...` `any`

## Returns

- `Card|nil`

## Source

- [`libgroup.cpp:938`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libgroup.cpp#L938)
- [`Define/def.lua:4105`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L4105)

## Used By

The Standard card-script index contains no direct reference to `Group.SearchCard`.
