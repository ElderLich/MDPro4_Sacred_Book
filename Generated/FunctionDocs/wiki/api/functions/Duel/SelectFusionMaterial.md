# Duel.SelectFusionMaterial

## Signature

```lua
Duel.SelectFusionMaterial(int player, Card c, Group g, [Card|nil gc], [int chkf], [bool not_material]) -> Group
```

## Description

Lets player select a valid Fusion Material group for Fusion Monster c from g and returns the selected Group.
gc, when supplied, must be included. The returned Group also contains gc, matching the core selection behavior.

## Parameters

- `player` `int`
- `c` `Card`
- `g` `Group`
- `gc` `Card|nil` optional
- `chkf` `int` optional - default: PLAYER_NONE
- `not_material` `bool` optional - default: false

## Returns

- `Group`

## Source

- [`libduel.cpp:4993`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4993)
- [`Define/def.lua:2933`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2933)
