# Group.CancelableSelect

## Signature

```lua
Group.CancelableSelect(Group g, int player, int min, int max, [Card|Group|nil ex]) -> Group|nil
```

## Description

Lets player select min to max cards from g, excluding ex; the selection can be canceled and return nil.

## Parameters

- `g` `Group`
- `player` `int`
- `min` `int`
- `max` `int`
- `ex` `Card|Group|nil` optional

## Returns

- `Group|nil`

## Source

- [`libgroup.cpp:923`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libgroup.cpp#L923)
- [`Define/def.lua:3976`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3976)
