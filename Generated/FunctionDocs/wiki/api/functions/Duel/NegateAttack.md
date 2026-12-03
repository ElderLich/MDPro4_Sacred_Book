# Duel.NegateAttack

## Signature

```lua
Duel.NegateAttack() -> bool
```

## Description

Attempts to negate the current attack and returns whether the attack was successfully negated.
The core fails if there is no valid current attacker, if the attacker moved or changed field ID, if the attacker cannot attack, if the Damage Step state blocks attack negation, or if the attacker is not affected by the resolving effect.

## Returns

- `bool`

## Source

- [`libduel.cpp:4964`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4964)
- [`Define/def.lua:2676`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2676)
