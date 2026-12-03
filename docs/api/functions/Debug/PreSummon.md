# Debug.PreSummon

## Signature

```lua
Debug.PreSummon(Card c, int sum_type, [int sum_location]) -> void
```

## Description

Sets c's stored summon information to summon_type plus optional summon_location in the high word.

## Parameters

- `c` `Card`
- `sum_type` `int`
- `sum_location` `int` optional - default: 0

## Source

- [`libdebug.cpp:208`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libdebug.cpp#L208)
- [`Define/def.lua:4143`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L4143)

## Used By

The Standard card-script index contains no direct reference to `Debug.PreSummon`.
