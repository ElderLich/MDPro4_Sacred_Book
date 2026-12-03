# Card.GetMaterial

## Signature

```lua
Card.GetMaterial(Card c) -> Group
```

## Description

Returns a Group containing the cards currently stored as c's material cards.

## Parameters

- `c` `Card` - Card whose stored material list is being read.

## Returns

- `Group` - New Group containing c's stored material cards; the Group is empty if no material cards are stored.

## Source

- [`libcard.cpp:3573`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3573)
- [`Define/def.lua:869`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L869)
