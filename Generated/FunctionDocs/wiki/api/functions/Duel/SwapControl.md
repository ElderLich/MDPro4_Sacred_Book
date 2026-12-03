# Duel.SwapControl

## Signature

```lua
Duel.SwapControl(Card|Group targets1, Card|Group targets2, [int reset_phase], [int reset_count]) -> bool
```

## Description

Swaps control between two Cards or between two Groups and returns whether the swap processor succeeded.
reset_phase and reset_count are optional temporary-control reset settings.

## Parameters

- `targets1` `Card|Group`
- `targets2` `Card|Group`
- `reset_phase` `int` optional - default: 0
- `reset_count` `int` optional - default: 0

## Returns

- `bool`

## Source

- [`libduel.cpp:4911`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4911)
- [`Define/def.lua:2339`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2339)
