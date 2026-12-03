# Auxiliary.FCheckMixGoal

## Signature

```lua
Auxiliary.FCheckMixGoal(Group sg, int tp, Card fc, bool sub, int chkfnf, ... function) -> bool
```

## Description

Final group check for mixed Fusion Materials. It validates mandatory Fusion Materials, Tune Magician restrictions, Extra Monster Zone availability, and additional Fusion goal hooks.

## Parameters

- `sg` `Group`
- `tp` `int`
- `fc` `Card`
- `sub` `bool`
- `chkfnf` `int`
- `...` `function`

## Returns

- `bool` - true if sg is a valid mixed Fusion Material group.

## Source

- [`Utilities/procedure.lua:967`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/procedure.lua#L967)

## Used By

The Standard card-script index contains no direct reference to `Auxiliary.FCheckMixGoal`.
