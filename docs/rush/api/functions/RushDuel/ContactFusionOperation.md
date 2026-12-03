# RushDuel.ContactFusionOperation

Alias: `RD.ContactFusionOperation`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.ContactFusionOperation(e, tp, eg, ep, ev, re, r, rp, c)
```

## Description

Sets the saved group as the Contact Fusion Monster's materials and returns them using the Deck shuffle sequence with the material, Fusion and cost reasons. Releases the group afterward.

### Upstream source comment

```text
接触融合术: 处理
```


## Source

[`Rush/Utilities/RDFusion.lua:301`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L301)

```lua
function RushDuel.ContactFusionOperation(e, tp, eg, ep, ev, re, r, rp, c)
    local g = e:GetLabelObject()
    c:SetMaterial(g)
    Duel.SendtoDeck(g, nil, SEQ_DECKSHUFFLE, REASON_MATERIAL + REASON_FUSION + REASON_COST)
    g:DeleteGroup()
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.EnableContactFusion`](/rush/api/functions/RushDuel/EnableContactFusion).

```lua
e:SetOperation(RushDuel.ContactFusionOperation)
```

[Read the call in RDFusion.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L262)
