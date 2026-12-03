# Card.IsCanBeDisabledByEffect

## Signature

```lua
Card.IsCanBeDisabledByEffect(Card c, Effect e, [bool isMonsterEffect]) -> bool
```

## Description

Checks whether c's effects can be negated by e.
Cards that are already negated, have no original effects, or are unaffected by e cannot be negated.
The optional third parameter indicates whether this is a monster effect.

## Parameters

- `c` `Card`
- `e` `Effect`
- `isMonsterEffect` `bool` optional

## Returns

- `bool`

## Source

- [`libcard.cpp:3705`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3705)
- [`Define/def.lua:1738`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1738)
