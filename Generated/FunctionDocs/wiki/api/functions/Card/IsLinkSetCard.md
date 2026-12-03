# Card.IsLinkSetCard

## Signature

```lua
Card.IsLinkSetCard(Card c, int setcode1, [int setcode2], [... int]) -> bool
```

## Description

Checks whether c can be treated as any supplied setcode while used as Link Material. Nil setcode arguments are skipped.

## Parameters

- `c` `Card`
- `setcode1` `int`
- `setcode2` `int` optional
- `...` `int` optional

## Returns

- `bool`

## Source

- [`libcard.cpp:3450`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3450)
- [`Define/def.lua:165`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L165)
