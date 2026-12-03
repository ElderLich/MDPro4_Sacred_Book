# Group.CheckWithSumGreater

## Signature

```lua
Group.CheckWithSumGreater(Group g, function f, int acc, [... any]) -> bool
```

## Description

Checks whether g can satisfy an f-sum of at least acc.
Cards previously set with Duel.SetSelectedCard are forced into the sum and the must-select list is cleared before returning.

## Parameters

- `g` `Group`
- `f` `function`
- `acc` `int`
- `...` `any` optional

## Returns

- `bool`

## Source

- [`libgroup.cpp:927`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libgroup.cpp#L927)
- [`Define/def.lua:4023`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L4023)
