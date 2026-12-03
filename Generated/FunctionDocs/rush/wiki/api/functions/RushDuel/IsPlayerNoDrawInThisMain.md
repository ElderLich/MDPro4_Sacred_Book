# RushDuel.IsPlayerNoDrawInThisMain

Alias: `RD.IsPlayerNoDrawInThisMain`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsPlayerNoDrawInThisMain(player)
```

## Description

Returns true when the player lacks the current Main Phase draw flag. Use after checking that the effect is being used in the intended phase.

### Upstream source comment

```text
条件: 玩家在这次主要阶段没有抽卡
```


## Source

[`Rush/Utilities/RDCondition.lua:73`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L73)

```lua
function RushDuel.IsPlayerNoDrawInThisMain(player)
    return Duel.GetFlagEffect(player, FLAG_HAS_DRAW_IN_MAIN_PHASE) == 0
end
```
