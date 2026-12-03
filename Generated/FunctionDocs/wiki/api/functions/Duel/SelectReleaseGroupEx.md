# Duel.SelectReleaseGroupEx

## Signature

```lua
Duel.SelectReleaseGroupEx(int player, [function|nil f], int min, int max, int reason, bool use_hand, [Card|Group|nil ex], ... any) -> Group
```

## Description

Lets player select min to max cards that can be Tributed/Released for effect purposes, optionally excluding ex and applying filter f.

## Parameters

- `player` `int`
- `f` `function|nil` optional
- `min` `int`
- `max` `int`
- `reason` `int`
- `use_hand` `bool`
- `ex` `Card|Group|nil` optional
- `...` `any`

## Returns

- `Group`

## Source

- [`libduel.cpp:4983`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4983)
- [`Define/def.lua:2841`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2841)
