# RushDuel.CreateFusionSummonFlag

Alias: `RD.CreateFusionSummonFlag`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CreateFusionSummonFlag(card, flag)
```

## Description

Registers and returns a Special Summon success listener that flags the card when its summon type includes Fusion. The flag lasts until a standard reset.

### Upstream source comment

```text
记录融合术召唤的状态
```


## Source

[`Rush/Utilities/RDSummon.lua:308`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L308)

```lua
function RushDuel.CreateFusionSummonFlag(card, flag)
    local e1 = Effect.CreateEffect(card)
    e1:SetType(EFFECT_TYPE_SINGLE + EFFECT_TYPE_CONTINUOUS)
    e1:SetCode(EVENT_SPSUMMON_SUCCESS)
    e1:SetProperty(EFFECT_FLAG_CANNOT_DISABLE)
    e1:SetLabel(flag)
    e1:SetCondition(RushDuel.FusionSummonFlagCondition)
    e1:SetOperation(RushDuel.FusionSummonFlagOperation)
    card:RegisterEffect(e1)
    return e1
end
```
