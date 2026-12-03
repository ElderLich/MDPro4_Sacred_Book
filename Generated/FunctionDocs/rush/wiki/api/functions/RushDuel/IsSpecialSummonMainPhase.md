# RushDuel.IsSpecialSummonMainPhase

Alias: `RD.IsSpecialSummonMainPhase`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsSpecialSummonMainPhase(card, type)
```

## Description

Checks the Special Summon reason, the monster's Special Summon turn status and its Rush Main Phase summon marker. Supply type to require a particular Summon type as well.

### Upstream source comment

```text
条件: 这张卡特殊召唤的自己主要阶段
```


## Source

[`Rush/Utilities/RDCondition.lua:42`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L42)

```lua
function RushDuel.IsSpecialSummonMainPhase(card, type)
    return card:IsReason(REASON_SPSUMMON) and card:IsStatus(STATUS_SPSUMMON_TURN) and card:GetFlagEffect(FLAG_SUMMON_MAIN_PHASE) ~= 0
        and (not type or card:IsSummonType(type))
end
```
