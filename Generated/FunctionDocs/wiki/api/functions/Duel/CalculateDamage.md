# Duel.CalculateDamage

## Signature

```lua
Duel.CalculateDamage(Card attacker, Card|nil attack_target, [bool new_attack]) -> void
```

## Description

Starts damage calculation between attacker and attack_target, or a direct attack when attack_target is nil.
new_attack is optional and is passed to the damage-step processor. If attacker and attack_target are the same card, the binding returns no value and does not start damage calculation.

## Parameters

- `attacker` `Card`
- `attack_target` `Card|nil`
- `new_attack` `bool` optional - default: false

## Source

- [`libduel.cpp:4925`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4925)
- [`Define/def.lua:2425`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2425)
