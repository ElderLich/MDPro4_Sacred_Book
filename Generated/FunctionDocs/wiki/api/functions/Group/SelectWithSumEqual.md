# Group.SelectWithSumEqual

## Signature

```lua
Group.SelectWithSumEqual(Group g, int player, function f, int acc, int min, int max, [... any]) -> Group|nil
```

## Description

Lets player select cards from g whose f-sum equals acc using between min and max cards.
Cards previously set with Duel.SetSelectedCard are forced into the sum, removed from the selectable pool, cleared afterward, and are not included in the returned Group.

## Parameters

- `g` `Group`
- `player` `int`
- `f` `function`
- `acc` `int`
- `min` `int`
- `max` `int`
- `...` `any` optional

## Returns

- `Group|nil` - Selected optional cards, or nil for invalid player.

## Source

- [`libgroup.cpp:926`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libgroup.cpp#L926)
- [`Define/def.lua:4010`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L4010)
