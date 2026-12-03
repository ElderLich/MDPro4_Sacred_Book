# Card.IsOriginalCodeRule

## Signature

```lua
Card.IsOriginalCodeRule(Card c, int code1, [int code2], [... int]) -> bool
```

## Description

Checks whether c's rule-original card code matches any supplied code.
Nil code arguments are skipped. For double-code cards, the core checks both rule-original codes; otherwise it checks the card's duel code.

## Parameters

- `c` `Card`
- `code1` `int`
- `code2` `int` optional
- `...` `int` optional

## Returns

- `bool`

## Source

- [`libcard.cpp:3534`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3534)
- [`Define/def.lua:626`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L626)
