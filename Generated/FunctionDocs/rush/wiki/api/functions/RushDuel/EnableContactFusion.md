# RushDuel.EnableContactFusion

Alias: `RD.EnableContactFusion`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.EnableContactFusion(card, desc)
```

## Description

Registers and returns an Extra Deck Fusion Summon procedure that uses face-up monsters you control and returns them to the Deck as its cost.

### Upstream source comment

```text
可以进行接触融合术
```


## Source

[`Rush/Utilities/RDFusion.lua:253`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L253)

```lua
function RushDuel.EnableContactFusion(card, desc)
    local e = Effect.CreateEffect(card)
    e:SetDescription(desc)
    e:SetType(EFFECT_TYPE_FIELD)
    e:SetCode(EFFECT_SPSUMMON_PROC)
    e:SetProperty(EFFECT_FLAG_CANNOT_DISABLE + EFFECT_FLAG_UNCOPYABLE)
    e:SetRange(LOCATION_EXTRA)
    e:SetCondition(RushDuel.ContactFusionCondition)
    e:SetTarget(RushDuel.ContactFusionTarget)
    e:SetOperation(RushDuel.ContactFusionOperation)
    e:SetValue(SUMMON_TYPE_FUSION)
    card:RegisterEffect(e)
    return e
end
```
