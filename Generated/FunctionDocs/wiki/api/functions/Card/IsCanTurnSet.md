# Card.IsCanTurnSet

## Signature

```lua
Card.IsCanTurnSet(Card c) -> bool
```

## Description

Checks whether c can be turned face-down by the current reason player.
The core returns false for Link Monsters, Tokens, already face-down cards, and cards or players affected by EFFECT_CANNOT_TURN_SET.

## Parameters

- `c` `Card` - Card checked for whether it can be turned face-down.

## Returns

- `bool` - True if c can be turned face-down by the current reason player.

## Source

- [`libcard.cpp:3692`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3692)
- [`Define/def.lua:1645`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1645)
