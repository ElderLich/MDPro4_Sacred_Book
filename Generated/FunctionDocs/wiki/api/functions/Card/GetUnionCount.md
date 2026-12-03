# Card.GetUnionCount

## Signature

```lua
Card.GetUnionCount(Card c) -> int,int
```

## Description

Returns two values for c: the number of modern Union cards equipped to it, then the number of old Union cards equipped to it.
The local core counts equipped cards with TYPE_UNION plus EFFECT_UNION_STATUS or EFFECT_OLDUNION_STATUS.

## Parameters

- `c` `Card` - Monster whose equipped Union cards should be counted.

## Returns

- `int` - Number of equipped modern Union cards.
- `int` - Number of equipped old Union cards.

## Source

- [`libcard.cpp:3581`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3581)
- [`Define/def.lua:913`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L913)
