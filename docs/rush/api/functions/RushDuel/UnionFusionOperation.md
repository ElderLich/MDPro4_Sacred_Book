# RushDuel.UnionFusionOperation

Alias: `RD.UnionFusionOperation`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.UnionFusionOperation(e, tp, eg, ep, ev, re, r, rp, c)
```

## Description

Records the saved Group as Fusion Materials, sends it to the bottom of the Deck using the ordering helper and the Fusion, material and cost reasons, then releases the saved Group.

### Upstream source comment

```text
同盟融合术: 处理
```


## Source

[`Rush/Utilities/RDFusion.lua:357`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L357)

```lua
function RushDuel.UnionFusionOperation(e, tp, eg, ep, ev, re, r, rp, c)
    local g = e:GetLabelObject()
    c:SetMaterial(g)
    RushDuel.SendToDeckSort(g, SEQ_DECKBOTTOM, REASON_MATERIAL + REASON_FUSION + REASON_COST, tp)
    g:DeleteGroup()
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.EnableUnionFusion`](/rush/api/functions/RushDuel/EnableUnionFusion).

```lua
e:SetOperation(RushDuel.UnionFusionOperation)
```

[Read the call in RDFusion.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L318)
