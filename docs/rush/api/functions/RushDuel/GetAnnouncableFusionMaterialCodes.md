# RushDuel.GetAnnouncableFusionMaterialCodes

Alias: `RD.GetAnnouncableFusionMaterialCodes`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.GetAnnouncableFusionMaterialCodes(card, target)
```

## Description

Returns a list of the named Fusion Material codes recorded on target, excluding names currently matched by card. An empty list means no alternative name is available to announce.

### Upstream source comment

```text
获取可以宣言的融合素材的卡名
```


## Source

[`Rush/Utilities/RDFusion.lua:645`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L645)

```lua
function RushDuel.GetAnnouncableFusionMaterialCodes(card, target)
    local codes = {}
    local code = card:GetCode()
    for code, _ in pairs(target.material or {}) do
        if not card:IsCode(code) then
            table.insert(codes, code)
        end
    end
    return codes
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.IsCanAnnounceFusionMaterialCode`](/rush/api/functions/RushDuel/IsCanAnnounceFusionMaterialCode).

```lua
local codes = RushDuel.GetAnnouncableFusionMaterialCodes(card, target)
```

[Read the call in RDCondition.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L189)

Also used by [`RushDuel.AnnounceFusionMaterialCode`](/rush/api/functions/RushDuel/AnnounceFusionMaterialCode).
