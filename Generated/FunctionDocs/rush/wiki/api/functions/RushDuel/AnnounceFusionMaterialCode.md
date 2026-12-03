# RushDuel.AnnounceFusionMaterialCode

Alias: `RD.AnnounceFusionMaterialCode`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AnnounceFusionMaterialCode(player, card, target)
```

## Description

Lets player announce one named material listed on target whose code differs from card's names. Returns the chosen code, or nil if no such code exists.

### Upstream source comment

```text
宣言融合素材的卡名
```


## Source

[`Rush/Utilities/RDFusion.lua:657`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L657)

```lua
function RushDuel.AnnounceFusionMaterialCode(player, card, target)
    local codes = RushDuel.GetAnnouncableFusionMaterialCodes(card, target)
    if #codes > 0 then
        return RushDuel.AnnounceCodes(player, codes)
    else
        return nil
    end
end
```
