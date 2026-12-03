# Card.IsSpecialSummonable

## Signature

```lua
Card.IsSpecialSummonable(Card c, [int sum_type]) -> bool
```

## Description

Checks whether c can currently be Special Summoned by the current reason player under sum_type, defaulting to 0.
This is a broad core check. For effect resolution and activation filters, prefer Card.IsCanBeSpecialSummoned so the effect, target player, position, nocheck, nolimit, and zone match the later Duel.SpecialSummon call.

## Parameters

- `c` `Card` - Card being checked.
- `sum_type` `int` optional - Summon type value to test; default: 0.

## Returns

- `bool` - True if the core currently considers c Special Summonable under that summon type.

## Source

- [`libcard.cpp:3633`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3633)
- [`Define/def.lua:1259`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1259)

## Guided Examples

Learn how to use this function in context:

- [Special Summon-Only Monster Guide](/learn/special-summon-only-monsters)

## Used By

The Standard card-script index contains no direct reference to `Card.IsSpecialSummonable`.
