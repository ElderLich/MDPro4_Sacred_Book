# Duel.IsAbleToEnterBP

## Signature

```lua
Duel.IsAbleToEnterBP() -> bool
```

## Description

Checks whether the current turn player can still enter the Battle Phase.
The core requires the duel to allow first-turn attacks or not be turn 1, the current phase to be before PHASE_BATTLE_START, and the turn player not to be affected by EFFECT_CANNOT_BP.

## Returns

- `bool`

## Source

- [`libduel.cpp:5075`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5075)
- [`Define/def.lua:3518`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3518)
