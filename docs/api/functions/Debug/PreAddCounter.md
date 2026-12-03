# Debug.PreAddCounter

## Signature

```lua
Debug.PreAddCounter(Card c, int counter_type, [int count]) -> void
```

## Description

Adds count counters of countertype directly to c for field setup; count defaults to 1.

## Parameters

- `c` `Card`
- `counter_type` `int`
- `count` `int` optional - default: 0

## Source

- [`libdebug.cpp:211`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libdebug.cpp#L211)
- [`Define/def.lua:4160`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L4160)

## Used By

The Standard card-script index contains no direct reference to `Debug.PreAddCounter`.
