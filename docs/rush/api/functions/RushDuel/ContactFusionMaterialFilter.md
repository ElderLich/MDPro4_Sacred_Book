# RushDuel.ContactFusionMaterialFilter

Alias: `RD.ContactFusionMaterialFilter`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.ContactFusionMaterialFilter(c, fc)
```

## Description

Accepts a face-up card that can be used as material for fc and can return to the Deck or Extra Deck as a cost.

### Upstream source comment

```text
接触融合术: 素材过滤
```


## Source

[`Rush/Utilities/RDFusion.lua:268`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L268)

```lua
function RushDuel.ContactFusionMaterialFilter(c, fc)
    return c:IsFaceup() and c:IsCanBeFusionMaterial(fc) and c:IsAbleToDeckOrExtraAsCost()
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.ContactFusionCondition`](/rush/api/functions/RushDuel/ContactFusionCondition).

```lua
local mg = Duel.GetMatchingGroup(RushDuel.ContactFusionMaterialFilter, tp, LOCATION_MZONE, 0, c, c)
```

[Read the call in RDFusion.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L281)

Also used by [`RushDuel.ContactFusionTarget`](/rush/api/functions/RushDuel/ContactFusionTarget).
