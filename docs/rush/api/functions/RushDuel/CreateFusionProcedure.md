# RushDuel.CreateFusionProcedure

Alias: `RD.CreateFusionProcedure`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CreateFusionProcedure(card, sub, insf, funcs, rep, min, max, checker)
```

## Description

Registers and returns an EFFECT_FUSION_MATERIAL on the monster. Its condition and operation use the specified fixed-slot predicates, repeatable predicate, count bounds and optional whole-group check.

### Upstream source comment

```text
创建融合手续
```


## Source

[`Rush/Utilities/RDFusion.lua:136`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L136)

```lua
function RushDuel.CreateFusionProcedure(card, sub, insf, funcs, rep, min, max, checker)
    local e = Effect.CreateEffect(card)
    e:SetType(EFFECT_TYPE_SINGLE)
    e:SetCode(EFFECT_FUSION_MATERIAL)
    e:SetProperty(EFFECT_FLAG_CANNOT_DISABLE + EFFECT_FLAG_UNCOPYABLE)
    e:SetCondition(RushDuel.FusionProcedureCondition(sub, insf, funcs, rep, min, max, checker))
    e:SetOperation(RushDuel.FusionProcedureOperation(sub, insf, funcs, rep, min, max, checker))
    card:RegisterEffect(e)
    return e
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.AddFusionProcedure`](/rush/api/functions/RushDuel/AddFusionProcedure).

```lua
return RushDuel.CreateFusionProcedure(card, sub, insf, funcs, nil, 0, 0, nil)
```

[Read the call in RDFusion.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L33)

Also used by [`RushDuel.AddFusionProcedureRep`](/rush/api/functions/RushDuel/AddFusionProcedureRep), [`RushDuel.AddFusionProcedureSP`](/rush/api/functions/RushDuel/AddFusionProcedureSP).
