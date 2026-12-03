# RushDuel.AddSummonProcedureZero

Alias: `RD.AddSummonProcedureZero`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AddSummonProcedureZero(card, desc, condition, operation)
```

## Description

Registers and returns a Normal Summon procedure that lets a Level 5 or higher monster enter an open Monster Zone without Tributes. Accepts an extra condition and an optional summon operation.

### Upstream source comment

```text
添加不用解放的妥协召唤手续
```


## Source

[`Rush/Utilities/RDSummon.lua:19`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L19)

```lua
function RushDuel.AddSummonProcedureZero(card, desc, condition, operation)
    local e1 = Effect.CreateEffect(card)
    e1:SetDescription(desc)
    e1:SetType(EFFECT_TYPE_SINGLE)
    e1:SetCode(EFFECT_SUMMON_PROC)
    e1:SetProperty(EFFECT_FLAG_CANNOT_DISABLE + EFFECT_FLAG_UNCOPYABLE)
    e1:SetCondition(RushDuel.SummonProcedureConditionZero(condition))
    if operation ~= nil then
        e1:SetOperation(operation)
    end
    e1:SetValue(SUMMON_VALUE_ZERO + SUMMON_VALUE_SELF)
    card:RegisterEffect(e1)
    return e1
end
```
