# RushDuel.FusionMaterialFilter

Alias: `RD.FusionMaterialFilter`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.FusionMaterialFilter(c, filter, e)
```

## Description

Returns whether a potential material passes the optional filter(c) and, when an effect is supplied, is susceptible to that effect.

### Upstream source comment

```text
融合召唤 - 素材过滤
```


## Source

[`Rush/Utilities/RDFusion.lua:396`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L396)

```lua
function RushDuel.FusionMaterialFilter(c, filter, e)
    return (not filter or filter(c)) and (not e or not c:IsImmuneToEffect(e))
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.GetFusionSummonData`](/rush/api/functions/RushDuel/GetFusionSummonData).

```lua
local mg = Duel.GetFusionMaterial(tp):Filter(RushDuel.FusionMaterialFilter, except, matfilter, effect)
```

[Read the call in RDFusion.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L419)
