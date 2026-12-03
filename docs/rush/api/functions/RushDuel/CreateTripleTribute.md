# RushDuel.CreateTripleTribute

Alias: `RD.CreateTripleTribute`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CreateTripleTribute(source, card, desc, value, forced)
```

## Description

Registers and returns a field procedure letting the monster carrying it serve as all three Tributes for an eligible monster in its controller's hand. The value predicate and the hand monster's triple-Tribute flag must both allow the summon.

### Upstream source comment

```text
三重解放 (临时处理方法)
```


## Source

[`Rush/Utilities/RDSummon.lua:327`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L327)

```lua
function RushDuel.CreateTripleTribute(source, card, desc, value, forced)
    local e1 = Effect.CreateEffect(source)
    e1:SetDescription(desc)
    e1:SetType(EFFECT_TYPE_FIELD)
    e1:SetCode(EFFECT_SUMMON_PROC)
    e1:SetRange(LOCATION_MZONE)
    e1:SetTargetRange(LOCATION_HAND, 0)
    e1:SetCondition(RushDuel.TripleTributeCondition)
    e1:SetTarget(RushDuel.TripleTributeTarget(value))
    e1:SetOperation(RushDuel.TripleTributeOperation)
    e1:SetValue(SUMMON_TYPE_ADVANCE + SUMMON_VALUE_THREE + SUMMON_VALUE_SELF)
    card:RegisterEffect(e1, forced)
    return e1
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.AttachTripleTribute`](/rush/api/functions/RushDuel/AttachTripleTribute).

```lua
local e2 = RushDuel.CreateTripleTribute(e:GetHandler(), card, desc2, value, forced)
```

[Read the call in RDAttach.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L48)
