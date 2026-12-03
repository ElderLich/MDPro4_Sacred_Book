# Card.CancelToGrave

## Signature

```lua
Card.CancelToGrave(Card c, [bool cancel]) -> void
```

## Description

Cancels the confirmed-to-Graveyard state for c. If cancel is false, sets that state again.
This state is used for non-continuous Spell/Trap Cards activated on the field before they leave the field; while set, they cannot return to the hand or Deck and are sent to the Graveyard when the Chain ends.
Use this helper to keep such cards on the field, as with Swords of Revealing Light or Scrap-Iron Scarecrow.

## Parameters

- `c` `Card`
- `cancel` `bool` optional - default: true

## Source

- [`libcard.cpp:3709`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3709)
- [`Define/def.lua:1769`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1769)
