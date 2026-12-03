# Auxiliary.FCheckMixRepGoal

## Signature

```lua
Auxiliary.FCheckMixRepGoal(int tp, Group sg, Card fc, bool sub, int chkfnf, function fun1, int minc, int maxc, ... function) -> bool
```

## Description

Final goal check for mixed-repeat Fusion Materials. It validates selected count limits, Extra Monster Zone availability, additional Fusion hooks, and fixed/repeated material requirements.

## Parameters

- `tp` `int`
- `sg` `Group`
- `fc` `Card`
- `sub` `bool`
- `chkfnf` `int`
- `fun1` `function`
- `minc` `int`
- `maxc` `int`
- `...` `function`

## Returns

- `bool` - true if sg is a valid mixed-repeat Fusion Material group.

## Source

- [`Utilities/procedure.lua:1109`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/procedure.lua#L1109)

## Used By

The Standard card-script index contains no direct reference to `Auxiliary.FCheckMixRepGoal`.
