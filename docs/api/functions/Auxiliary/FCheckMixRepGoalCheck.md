# Auxiliary.FCheckMixRepGoalCheck

## Signature

```lua
Auxiliary.FCheckMixRepGoalCheck(int tp, Group sg, Card fc, int chkfnf) -> bool
```

## Description

Shared precheck for mixed-repeat Fusion Material goals. It rejects invalid Tune Magician combinations, missing mandatory Fusion Materials, and failed goal hooks.

## Parameters

- `tp` `int`
- `sg` `Group`
- `fc` `Card`
- `chkfnf` `int`

## Returns

- `bool` - true if shared mixed-repeat goal prechecks pass.

## Source

- [`Utilities/procedure.lua:1102`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/procedure.lua#L1102)

## Used By

The Standard card-script index contains no direct reference to `Auxiliary.FCheckMixRepGoalCheck`.
