# RushDuel.IsPlayerCanActivateTrapBattle

Alias: `RD.IsPlayerCanActivateTrapBattle`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsPlayerCanActivateTrapBattle(player)
```

## Description

Requires the absence of both the general Trap-activation marker and the separate Battle Phase Trap prohibition. The caller supplies the timing context.

### Upstream source comment

```text
条件: 玩家是否能够在战斗阶段发动陷阱卡
```


## Source

[`Rush/Utilities/RDCondition.lua:421`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L421)

```lua
function RushDuel.IsPlayerCanActivateTrapBattle(player)
    return RushDuel.IsPlayerCanActivateTrap(player) and not Duel.IsPlayerAffectedByEffect(player, EFFECT_PLAYER_CANNOT_ACTIVATE_TRAP_BATTLE)
end
```
