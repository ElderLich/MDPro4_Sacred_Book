# RushDuel.EnableUnionFusion

Alias: `RD.EnableUnionFusion`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.EnableUnionFusion(card, desc)
```

## Description

Registers and returns an Extra Deck Fusion Summon procedure that can use face-up cards across your field, including equipped cards, and sends the materials to the bottom of the Deck as its cost.

### Upstream source comment

```text
可以进行同盟融合术
```


## Source

[`Rush/Utilities/RDFusion.lua:309`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L309)

```lua
function RushDuel.EnableUnionFusion(card, desc)
    local e = Effect.CreateEffect(card)
    e:SetDescription(desc)
    e:SetType(EFFECT_TYPE_FIELD)
    e:SetCode(EFFECT_SPSUMMON_PROC)
    e:SetProperty(EFFECT_FLAG_CANNOT_DISABLE + EFFECT_FLAG_UNCOPYABLE)
    e:SetRange(LOCATION_EXTRA)
    e:SetCondition(RushDuel.UnionFusionCondition)
    e:SetTarget(RushDuel.UnionFusionTarget)
    e:SetOperation(RushDuel.UnionFusionOperation)
    e:SetValue(SUMMON_TYPE_FUSION)
    card:RegisterEffect(e)
    return e
end
```
