# Card.AddCounter

## Signature

```lua
Card.AddCounter(Card c, int countertype, int count, [bool singly]) -> bool
```

## Description

Attempts to add count counters of countertype to c and returns whether the core accepted the addition.
The card must be affected by the resolving reason effect. The current reason player is used as the player adding the counters. When singly is true, counter-limit checks allow a partial addition up to the remaining limit.

## Parameters

- `c` `Card`
- `countertype` `int`
- `count` `int`
- `singly` `bool` optional - default: false

## Returns

- `bool`

## Source

- [`libcard.cpp:3686`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3686)
- [`Define/def.lua:1598`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1598)
