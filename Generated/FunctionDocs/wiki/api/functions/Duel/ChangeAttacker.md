# Duel.ChangeAttacker

## Signature

```lua
Duel.ChangeAttacker(Card c, [bool ignore_count]) -> void
```

## Description

Changes the current attacking monster to attacker.
Unless ignore_count is true, the new attacker gains an attack announcement count, and during the Damage Phase also gains attacked-count and attacked-card records.

## Parameters

- `c` `Card`
- `ignore_count` `bool` optional - default: false

## Source

- [`libduel.cpp:4923`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4923)
- [`Define/def.lua:2413`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2413)
