# Duel.CheckLocation

## Signature

```lua
Duel.CheckLocation(int player, int location, int sequence) -> bool
```

## Description

Checks whether player can use the given sequence in location.
For Pendulum Zone checks, use LOCATION_PZONE with sequence 0 for the left Pendulum Zone or sequence 1 for the right Pendulum Zone.

## Parameters

- `player` `int`
- `location` `int` - Location constant to inspect, such as LOCATION_MZONE, LOCATION_SZONE, or LOCATION_PZONE.
- `sequence` `int` - Sequence inside that location.

## Returns

- `bool` - true if that exact location sequence is usable.

## Source

- [`libduel.cpp:4948`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4948)
- [`Define/def.lua:2574`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2574)
