# Card.IsRelateToChain

## Signature

```lua
Card.IsRelateToChain(Card c, [int chainc]) -> bool
```

## Description

Checks whether c is still related to chainc.
The activating card and cards selected as targets with Duel.SetTargetCard or Duel.SelectTarget automatically become related to that Chain. The relation is lost when the card leaves the expected place.

## Parameters

- `c` `Card`
- `chainc` `int` optional - default: 0

## Returns

- `bool`

## Source

- [`libcard.cpp:3621`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3621)
- [`Define/def.lua:1185`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1185)
