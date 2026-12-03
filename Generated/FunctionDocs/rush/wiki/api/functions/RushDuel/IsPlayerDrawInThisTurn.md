# RushDuel.IsPlayerDrawInThisTurn

Alias: `RD.IsPlayerDrawInThisTurn`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsPlayerDrawInThisTurn(player)
```

## Description

Tests the player's FLAG_HAS_DRAW_IN_TURN marker, registered on EVENT_DRAW and cleared at the End Phase.

### Upstream source comment

```text
条件: 玩家在这个回合有抽卡
```


## Source

[`Rush/Utilities/RDCondition.lua:77`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L77)

```lua
function RushDuel.IsPlayerDrawInThisTurn(player)
    return Duel.GetFlagEffect(player, FLAG_HAS_DRAW_IN_TURN) ~= 0
end
```
