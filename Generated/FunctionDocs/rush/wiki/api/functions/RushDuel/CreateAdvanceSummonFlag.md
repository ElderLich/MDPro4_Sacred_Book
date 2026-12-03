# RushDuel.CreateAdvanceSummonFlag

Alias: `RD.CreateAdvanceSummonFlag`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CreateAdvanceSummonFlag(card, flag)
```

## Description

Registers and returns a Normal Summon success listener that flags the card only when it was Tribute Summoned. Later effects can read the flag until a standard reset.

### Upstream source comment

```text
记录攻击表示上级召唤的状态
```


## Source

[`Rush/Utilities/RDSummon.lua:289`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L289)

```lua
function RushDuel.CreateAdvanceSummonFlag(card, flag)
    local e1 = Effect.CreateEffect(card)
    e1:SetType(EFFECT_TYPE_SINGLE + EFFECT_TYPE_CONTINUOUS)
    e1:SetCode(EVENT_SUMMON_SUCCESS)
    e1:SetProperty(EFFECT_FLAG_CANNOT_DISABLE)
    e1:SetLabel(flag)
    e1:SetCondition(RushDuel.AdvanceSummonFlagCondition)
    e1:SetOperation(RushDuel.AdvanceSummonFlagOperation)
    card:RegisterEffect(e1)
    return e1
end
```
