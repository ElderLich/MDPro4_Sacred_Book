# Card.IsCanBeSynchroMaterial

## Signature

```lua
Card.IsCanBeSynchroMaterial(Card c, [Card scard], [Card tuner]) -> bool
```

## Description

Checks whether c can be used as Synchro Material for scard, with tuner supplied when the core needs the paired Tuner.

## Parameters

- `c` `Card`
- `scard` `Card` optional
- `tuner` `Card` optional

## Returns

- `bool`

## Source

- [`libcard.cpp:3698`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3698)
- [`Define/def.lua:1689`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1689)
