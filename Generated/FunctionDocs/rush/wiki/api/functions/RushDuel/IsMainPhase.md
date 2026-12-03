# RushDuel.IsMainPhase

Alias: `RD.IsMainPhase`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsMainPhase()
```

## Description

Returns true in Main Phase 1 or 2 unless the turn player has FLAG_SKIP_MAIN_PHASE. Rush summon and flip trackers use this when recording the phase.

### Upstream source comment

```text
条件: 玩家的主要阶段
```


## Source

[`Rush/Utilities/RDCondition.lua:21`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L21)

```lua
function RushDuel.IsMainPhase()
    local player = Duel.GetTurnPlayer()
    if Duel.GetFlagEffect(player, FLAG_SKIP_MAIN_PHASE) ~= 0 then
        return false
    end
    local ph = Duel.GetCurrentPhase()
    return ph == PHASE_MAIN1 or ph == PHASE_MAIN2
end
```
