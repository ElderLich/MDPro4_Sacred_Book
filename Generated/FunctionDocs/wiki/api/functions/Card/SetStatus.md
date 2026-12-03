# Card.SetStatus

## Signature

```lua
Card.SetStatus(Card c, int status, bool enable) -> void
```

## Description

Sets or clears status on c.
This is an internal-status helper. The binding does nothing while c is copying another card's effect.

## Parameters

- `c` `Card`
- `status` `int`
- `enable` `bool`

## Source

- [`libcard.cpp:3567`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3567)
- [`Define/def.lua:840`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L840)
