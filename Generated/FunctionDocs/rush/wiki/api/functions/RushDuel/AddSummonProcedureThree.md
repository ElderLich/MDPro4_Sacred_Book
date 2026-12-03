# RushDuel.AddSummonProcedureThree

Alias: `RD.AddSummonProcedureThree`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AddSummonProcedureThree(card, desc, condition, filter, operation)
```

## Description

Registers and returns a three-Tribute procedure with optional condition, Tribute filter and follow-up operation. Marks the card as eligible for triple-Tribute helpers if its script has not already set that flag.

### Upstream source comment

```text
添加解放3只的妥协召唤手续
```


## Source

[`Rush/Utilities/RDSummon.lua:116`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L116)

::: details Read the full Lua implementation

```lua
function RushDuel.AddSummonProcedureThree(card, desc, condition, filter, operation)
    local e1 = Effect.CreateEffect(card)
    e1:SetDescription(desc)
    e1:SetType(EFFECT_TYPE_SINGLE)
    e1:SetCode(EFFECT_SUMMON_PROC)
    e1:SetProperty(EFFECT_FLAG_CANNOT_DISABLE + EFFECT_FLAG_UNCOPYABLE)
    e1:SetCondition(RushDuel.SummonProcedureConditionThree(filter, condition))
    e1:SetOperation(RushDuel.SummonProcedureOperationThree(filter, operation))
    e1:SetValue(SUMMON_TYPE_ADVANCE + SUMMON_VALUE_THREE + SUMMON_VALUE_SELF)
    card:RegisterEffect(e1)
    local mt = getmetatable(card)
    if mt.is_can_triple_tribute == nil then
        mt.is_can_triple_tribute = true
    end
    return e1
end
```

:::
