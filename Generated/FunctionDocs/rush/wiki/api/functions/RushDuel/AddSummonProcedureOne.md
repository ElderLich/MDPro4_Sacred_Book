# RushDuel.AddSummonProcedureOne

Alias: `RD.AddSummonProcedureOne`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AddSummonProcedureOne(card, desc, condition, filter, operation)
```

## Description

Registers and returns a one-Tribute alternative for a Level 7 or higher monster. The optional condition gates the summon, filter restricts the Tribute pool and operation receives the released materials.

### Upstream source comment

```text
添加解放1只的妥协召唤手续
```


## Source

[`Rush/Utilities/RDSummon.lua:45`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L45)

```lua
function RushDuel.AddSummonProcedureOne(card, desc, condition, filter, operation)
    local e1 = Effect.CreateEffect(card)
    e1:SetDescription(desc)
    e1:SetType(EFFECT_TYPE_SINGLE)
    e1:SetCode(EFFECT_SUMMON_PROC)
    e1:SetProperty(EFFECT_FLAG_CANNOT_DISABLE + EFFECT_FLAG_UNCOPYABLE)
    e1:SetCondition(RushDuel.SummonProcedureConditionOne(filter, condition))
    e1:SetOperation(RushDuel.SummonProcedureOperationOne(filter, operation))
    e1:SetValue(SUMMON_TYPE_ADVANCE + SUMMON_VALUE_ONE + SUMMON_VALUE_SELF)
    card:RegisterEffect(e1)
    return e1
end
```
