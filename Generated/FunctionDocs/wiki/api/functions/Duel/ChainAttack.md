# Duel.ChainAttack

## Signature

```lua
Duel.ChainAttack([Card c]) -> void
```

## Description

Marks the current attacker so it can make another attack, optionally against card c.
The binding only sets chain-attack state. It returns no Lua value and does nothing if there is no current attacker or the attacker is not affected by the resolving effect.

## Parameters

- `c` `Card` optional

## Source

- [`libduel.cpp:4965`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4965)
- [`Define/def.lua:2680`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2680)
