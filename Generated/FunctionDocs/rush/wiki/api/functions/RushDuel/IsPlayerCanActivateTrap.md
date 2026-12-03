# RushDuel.IsPlayerCanActivateTrap

Alias: `RD.IsPlayerCanActivateTrap`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsPlayerCanActivateTrap(player)
```

## Description

Checks that the player lacks the general Rush Trap-activation prohibition marker. Card-specific activation conditions must still be checked by the calling effect.

### Upstream source comment

```text
条件: 玩家是否能够发动陷阱卡
```


## Source

[`Rush/Utilities/RDCondition.lua:417`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L417)

```lua
function RushDuel.IsPlayerCanActivateTrap(player)
    return not Duel.IsPlayerAffectedByEffect(player, EFFECT_PLAYER_CANNOT_ACTIVATE_TRAP)
end
```
