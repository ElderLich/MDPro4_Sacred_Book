# Card.IsAbleToHandAsCost

## Signature

```lua
Card.IsAbleToHandAsCost(Card c) -> bool
```

## Description

Checks whether c can be returned to the hand as a cost.
This uses c's actual return destination and returns false when the card would go somewhere other than the player's hand, such as the Extra Deck.

## Parameters

- `c` `Card`

## Returns

- `bool`

## Source

- [`libcard.cpp:3647`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3647)
- [`Define/def.lua:1368`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1368)
