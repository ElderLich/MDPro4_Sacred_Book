# Auxiliary.SynchroRequireCheck

## Signature

```lua
Auxiliary.SynchroRequireCheck(int tp, Group|nil g) -> bool
```

## Description

Checks that g includes at least one monster matching each active Synchro Material requirement for tp. An empty set of requirements always passes.

## Parameters

- `tp` `int`
- `g` `Group|nil`

## Returns

- `bool`

## Source

- [`Utilities/procedure.lua:2332`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/procedure.lua#L2332)

## Used By

The Standard card-script index contains no direct reference to `Auxiliary.SynchroRequireCheck`.
