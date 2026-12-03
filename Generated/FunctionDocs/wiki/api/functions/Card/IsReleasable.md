# Card.IsReleasable

## Signature

```lua
Card.IsReleasable(Card c, [int reason]) -> bool
```

## Description

Checks whether c can be Released for a non-Summon reason by the current reason player.
reason defaults to REASON_COST. The core rejects cards being Summoned, Xyz Materials, cards in the GY or banished, Spell/Trap Cards in the hand, cards the player cannot release, and cards affected by EFFECT_UNRELEASABLE_NONSUM.

## Parameters

- `c` `Card`
- `reason` `int` optional - default: REASON_COST

## Returns

- `bool`

## Source

- [`libcard.cpp:3653`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3653)
- [`Define/def.lua:1400`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1400)
