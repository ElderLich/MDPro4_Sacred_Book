# RushDuel.AddSummonProcedureTwo

Alias: `RD.AddSummonProcedureTwo`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AddSummonProcedureTwo(card, desc, condition, filter, operation)
```

## Description

Registers and returns a two-Tribute procedure. The optional condition gates the summon, filter restricts eligible Tributes and operation receives the material Group after the release.

### Upstream source comment

```text
添加解放2只的妥协召唤手续
```


## Source

[`Rush/Utilities/RDSummon.lua:81`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L81)

```lua
function RushDuel.AddSummonProcedureTwo(card, desc, condition, filter, operation)
    local e1 = Effect.CreateEffect(card)
    e1:SetDescription(desc)
    e1:SetType(EFFECT_TYPE_SINGLE)
    e1:SetCode(EFFECT_SUMMON_PROC)
    e1:SetProperty(EFFECT_FLAG_CANNOT_DISABLE + EFFECT_FLAG_UNCOPYABLE)
    e1:SetCondition(RushDuel.SummonProcedureConditionTwo(filter, condition))
    e1:SetOperation(RushDuel.SummonProcedureOperationTwo(filter, operation))
    e1:SetValue(SUMMON_TYPE_ADVANCE + SUMMON_VALUE_TWO + SUMMON_VALUE_SELF)
    card:RegisterEffect(e1)
    return e1
end
```

## Used By

The Rush card-script index contains no direct reference to `RushDuel.AddSummonProcedureTwo`.
