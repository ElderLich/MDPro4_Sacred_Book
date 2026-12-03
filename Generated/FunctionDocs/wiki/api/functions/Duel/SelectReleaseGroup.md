# Duel.SelectReleaseGroup

## Signature

```lua
Duel.SelectReleaseGroup(int sel_player, [function|nil f], int min, int max, [Card|Group|nil ex], ... any) -> Group
```

## Description

Lets player select min to max releasable cards matching f, excluding ex, and returns the selected Group.
Extra arguments after ex are passed to f after the Card argument.

## Parameters

- `sel_player` `int`
- `f` `function|nil` optional
- `min` `int`
- `max` `int`
- `ex` `Card|Group|nil` optional
- `...` `any`

## Returns

- `Group`

## Source

- [`libduel.cpp:4981`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4981)
- [`Define/def.lua:2816`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2816)
