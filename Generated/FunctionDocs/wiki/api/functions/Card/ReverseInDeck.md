# Card.ReverseInDeck

## Signature

```lua
Card.ReverseInDeck(Card c) -> void
```

## Description

Marks c face-up while it is in the Deck.
If c is the current top card of the Main Deck, the core also sends the top-of-Deck update to the client.

## Parameters

- `c` `Card`

## Source

- [`libcard.cpp:3714`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3714)
- [`Define/def.lua:1803`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1803)
