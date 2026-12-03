# Card.RemoveCounter

## Signature

```lua
Card.RemoveCounter(Card c, int player, int countertype, int count, int reason) -> bool|nil
```

## Description

Removes count counters of countertype from c for reason, using player as the removing player.
When countertype is 0, the core clears every counter on c and returns no Lua value. Otherwise it yields and returns whether the requested counters were removed.

## Parameters

- `c` `Card`
- `player` `int`
- `countertype` `int`
- `count` `int`
- `reason` `int`

## Returns

- `bool|nil`

## Source

- [`libcard.cpp:3687`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3687)
- [`Define/def.lua:1607`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1607)
