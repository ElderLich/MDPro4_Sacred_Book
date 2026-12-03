# Duel.ChangeBattleDamage

## Signature

```lua
Duel.ChangeBattleDamage(int player, int value, [bool check]) -> void
```

## Description

Changes player battle damage for the current battle to value.
When check is true or omitted, existing 0 battle damage is left unchanged.

## Parameters

- `player` `int`
- `value` `int`
- `check` `bool` optional - default: true

## Source

- [`libduel.cpp:4927`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4927)
- [`Define/def.lua:2436`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2436)
