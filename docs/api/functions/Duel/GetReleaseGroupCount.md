# Duel.GetReleaseGroupCount

## Signature

```lua
Duel.GetReleaseGroupCount(int player, [bool use_hand], [int reason]) -> int
```

## Description

Returns the number of cards player can Tribute/Release for effect purposes. If use_hand is true, valid cards in the hand are included.

## Parameters

- `player` `int`
- `use_hand` `bool` optional - default: false
- `reason` `int` optional - default: REASON_COST

## Returns

- `int`

## Source

- [`libduel.cpp:4979`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4979)
- [`Define/def.lua:2795`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2795)

## Used By

The Standard card-script index contains no direct reference to `Duel.GetReleaseGroupCount`.
