# RushDuel.UnionFusionMaterialFilter

Alias: `RD.UnionFusionMaterialFilter`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.UnionFusionMaterialFilter(c, fc)
```

## Description

Accepts a face-up card that can serve as material for fc and return to the Deck or Extra Deck as a cost. Its caller searches both the Monster Zones and Spell &amp; Trap Zones.

### Upstream source comment

```text
同盟融合术: 素材过滤
```


## Source

[`Rush/Utilities/RDFusion.lua:324`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L324)

```lua
function RushDuel.UnionFusionMaterialFilter(c, fc)
    return c:IsFaceup() and c:IsCanBeFusionMaterial(fc) and c:IsAbleToDeckOrExtraAsCost()
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.UnionFusionCondition`](/rush/api/functions/RushDuel/UnionFusionCondition).

```lua
local mg = Duel.GetMatchingGroup(RushDuel.UnionFusionMaterialFilter, tp, LOCATION_ONFIELD, 0, c, c)
```

[Read the call in RDFusion.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L337)

Also used by [`RushDuel.UnionFusionTarget`](/rush/api/functions/RushDuel/UnionFusionTarget).
