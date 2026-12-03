# Card.GetSpecialSummonInfo

## Signature

```lua
Card.GetSpecialSummonInfo(Card c, ... int) -> ...
```

## Description

Returns Special Summon information for c.
Supported fields include SUMMON_INFO_CODE, SUMMON_INFO_CODE2, SUMMON_INFO_TYPE, SUMMON_INFO_LEVEL, SUMMON_INFO_RANK, SUMMON_INFO_ATTRIBUTE, SUMMON_INFO_RACE, SUMMON_INFO_ATTACK, SUMMON_INFO_DEFENSE, SUMMON_INFO_REASON_EFFECT, and SUMMON_INFO_REASON_PLAYER.

## Parameters

- `c` `Card`
- `...` `int`

## Returns

- `...`

## Source

- [`libcard.cpp:3528`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3528)
- [`Define/def.lua:574`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L574)
