# Card.IsMSetable

## Signature

```lua
Card.IsMSetable(Card c, bool ignore_count, [Effect|nil e], [int min], [int zone]) -> bool
```

## Description

Checks whether c can be Normal Set in a Monster Zone for the current reason player.
ignore_count skips the Normal Summon/Set count check. e checks Set legality for that effect, min is the minimum number of releases required, and zone restricts usable Monster Zones.

## Parameters

- `c` `Card`
- `ignore_count` `bool`
- `e` `Effect|nil` optional
- `min` `int` optional - default: 0
- `zone` `int` optional - default: 0x1f

## Returns

- `bool`

## Source

- [`libcard.cpp:3638`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3638)
- [`Define/def.lua:1308`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1308)
