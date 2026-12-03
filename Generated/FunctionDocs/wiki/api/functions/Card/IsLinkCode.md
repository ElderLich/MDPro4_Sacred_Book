# Card.IsLinkCode

## Signature

```lua
Card.IsLinkCode(Card c, int code1, [int code2], [... int]) -> bool
```

## Description

Checks whether c matches any supplied code while used as Link Material.
This includes c's current code, second code, and EFFECT_ADD_LINK_CODE values. If no link-code additions apply, the binding falls back to Card.IsCode.

## Parameters

- `c` `Card`
- `code1` `int`
- `code2` `int` optional
- `...` `int` optional

## Returns

- `bool`

## Source

- [`libcard.cpp:3445`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3445)
- [`Define/def.lua:135`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L135)
