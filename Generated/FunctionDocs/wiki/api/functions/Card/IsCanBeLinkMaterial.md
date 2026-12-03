# Card.IsCanBeLinkMaterial

## Signature

```lua
Card.IsCanBeLinkMaterial(Card c, [Card scard]) -> bool
```

## Description

Checks whether c can be used as Link Material, optionally for Link Monster scard.
Standard Link procedures call this before applying their own material filters.

## Parameters

- `c` `Card`
- `scard` `Card` optional - Link Monster that would use c as material.

## Returns

- `bool` - true if c may currently be used as Link Material for scard or for a generic Link Material check.

## Source

- [`libcard.cpp:3701`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3701)
- [`Define/def.lua:1707`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1707)
