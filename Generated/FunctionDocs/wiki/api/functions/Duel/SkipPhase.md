# Duel.SkipPhase

## Signature

```lua
Duel.SkipPhase(int player, int phase, int reset_flag, int reset_count, [int value]) -> void
```

## Description

Applies a temporary field effect that makes player skip phase.
The phase must be one of PHASE_DRAW, PHASE_STANDBY, PHASE_MAIN1, PHASE_BATTLE, PHASE_MAIN2, or PHASE_END. reset_count values of 0 or less are treated as 1, and value is stored on the generated skip effect.

## Parameters

- `player` `int`
- `phase` `int`
- `reset_flag` `int`
- `reset_count` `int`
- `value` `int` optional - default: 0

## Source

- [`libduel.cpp:4959`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4959)
- [`Define/def.lua:2653`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2653)
