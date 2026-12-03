# Card.GetBattleTarget

## Signature

```lua
Card.GetBattleTarget(Card c) -> Card|nil
```

## Description

Returns the monster currently battling c, or nil if c is not the current attacker or attack target.

## Parameters

- `c` `Card`

## Returns

- `Card|nil` - The monster battling c, or nil.

## Source

- [`libcard.cpp:3711`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3711)
- [`Define/def.lua:1780`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1780)
