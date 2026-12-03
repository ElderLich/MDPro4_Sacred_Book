# Card.SetCardTarget

## Signature

```lua
Card.SetCardTarget(Card c1, Card c2) -> void
```

## Description

Registers c2 as a persistent card target of c1.
This stores a card-target relation used by functions such as Card.GetCardTarget and by related-card disable checks; it is separate from Duel.SelectTarget's Chain target list.

## Parameters

- `c1` `Card`
- `c2` `Card`

## Source

- [`libcard.cpp:3594`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3594)
- [`Define/def.lua:989`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L989)
