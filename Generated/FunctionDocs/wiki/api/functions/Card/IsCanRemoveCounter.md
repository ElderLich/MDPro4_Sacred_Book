# Card.IsCanRemoveCounter

## Signature

```lua
Card.IsCanRemoveCounter(Card c, int player, int countertype, int count, int reason) -> bool|nil
```

## Description

Checks whether player can remove count counters of countertype from c for reason.

## Parameters

- `c` `Card`
- `player` `int`
- `countertype` `int`
- `count` `int`
- `reason` `int`

## Returns

- `bool|nil` - nil if player is invalid.

## Source

- [`libcard.cpp:3694`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3694)
- [`Define/def.lua:1663`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1663)
