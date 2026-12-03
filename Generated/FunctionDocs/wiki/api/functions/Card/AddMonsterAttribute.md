# Card.AddMonsterAttribute

## Signature

```lua
Card.AddMonsterAttribute(Card c, int type, [int attribute], [int race], [int level], [int atk], [int def]) -> void
```

## Description

Adds temporary monster properties to c through effects.
The binding clears STATUS_NO_LEVEL, applies EFFECT_PRE_MONSTER with type, and applies Attribute, Race, Level, base ATK, and base DEF changes for nonzero supplied values.

## Parameters

- `c` `Card`
- `type` `int`
- `attribute` `int` optional - default: 0
- `race` `int` optional - default: 0
- `level` `int` optional - default: 0
- `atk` `int` optional - default: 0
- `def` `int` optional - default: 0

## Source

- [`libcard.cpp:3708`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3708)
- [`Define/def.lua:1761`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1761)
