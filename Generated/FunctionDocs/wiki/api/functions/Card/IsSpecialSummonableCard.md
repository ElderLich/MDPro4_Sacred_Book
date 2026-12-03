# Card.IsSpecialSummonableCard

## Signature

```lua
Card.IsSpecialSummonableCard(Card c) -> bool
```

## Description

Checks whether c can be Special Summoned by a proper procedure.
c must have an available Special Summon procedure. This is useful for cards that look for monsters in the GY that already satisfy their revive-limit requirements and still have a legal procedure-style Special Summon path.

## Parameters

- `c` `Card` - Card being checked.

## Returns

- `bool` - True if c has an available proper Special Summon procedure in the current game state.

## Source

- [`libcard.cpp:3631`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3631)
- [`Define/def.lua:1247`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1247)
