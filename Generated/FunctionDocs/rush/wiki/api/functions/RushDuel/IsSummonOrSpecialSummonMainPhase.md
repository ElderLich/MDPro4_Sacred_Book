# RushDuel.IsSummonOrSpecialSummonMainPhase

Alias: `RD.IsSummonOrSpecialSummonMainPhase`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsSummonOrSpecialSummonMainPhase(card)
```

## Description

Requires a Normal or Special Summon reason and turn status and an active Main Phase summon marker. The marker expires at the phase boundary.

### Upstream source comment

```text
条件: 这张卡召唤·特殊召唤的自己主要阶段
```


## Source

[`Rush/Utilities/RDCondition.lua:47`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L47)

```lua
function RushDuel.IsSummonOrSpecialSummonMainPhase(card)
    return card:IsReason(REASON_SUMMON + REASON_SPSUMMON) and card:IsStatus(STATUS_SUMMON_TURN + STATUS_SPSUMMON_TURN)
        and card:GetFlagEffect(FLAG_SUMMON_MAIN_PHASE) ~= 0
end
```
