# Card.SetSPSummonOnce

## Signature

```lua
Card.SetSPSummonOnce(Card c, int spsummon_code) -> void
```

## Description

Marks c as sharing a once-per-turn Special Summon limit under spsummon_code.
Cards with the same nonzero spsummon_code share the limit for each player. The binding does nothing while c is copying another card's effect.

## Parameters

- `c` `Card`
- `spsummon_code` `int`

## Source

- [`libcard.cpp:3719`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3719)
- [`Define/def.lua:1838`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1838)
