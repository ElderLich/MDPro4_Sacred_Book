# Group.RandomSelect

## Signature

```lua
Group.RandomSelect(Group g, int player, int count) -> Group
```

## Description

Returns a new Group containing count randomly chosen cards from g.
count is clamped to g's size. The player argument is written to the random-selection message but does not influence the random choice.

## Parameters

- `g` `Group`
- `player` `int`
- `count` `int`

## Returns

- `Group`

## Source

- [`libgroup.cpp:922`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libgroup.cpp#L922)
- [`Define/def.lua:3967`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3967)
