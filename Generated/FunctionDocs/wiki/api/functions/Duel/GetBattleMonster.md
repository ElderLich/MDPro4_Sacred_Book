# Duel.GetBattleMonster

## Signature

```lua
Duel.GetBattleMonster(int player) -> Card|nil,Card|nil
```

## Description

Returns the monster controlled by player that is currently in battle, followed by the monster controlled by the opponent that is currently in battle.
Each return can be nil if there is no attacker or attack target for that controller.

## Parameters

- `player` `int`

## Returns

- `Card|nil` - Monster controlled by player.
- `Card|nil` - Monster controlled by the opponent.

## Source

- [`libduel.cpp:4963`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4963)
- [`Define/def.lua:2671`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2671)
