# Card.GetOriginalCodeRule

## Signature

```lua
Card.GetOriginalCodeRule(Card c) -> int,int|nil
```

## Description

Returns c's rule-original card code.
Double-code cards return two codes: the printed original code and the second rule code. Other cards return only the duel code used by the core.

## Parameters

- `c` `Card`

## Returns

- `int` - Primary rule-original code.
- `int|nil` - Second rule code, when present.

## Source

- [`libcard.cpp:3441`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3441)
- [`Define/def.lua:107`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L107)
