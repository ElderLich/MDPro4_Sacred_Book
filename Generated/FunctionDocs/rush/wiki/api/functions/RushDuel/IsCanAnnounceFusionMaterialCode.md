# RushDuel.IsCanAnnounceFusionMaterialCode

Alias: `RD.IsCanAnnounceFusionMaterialCode`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsCanAnnounceFusionMaterialCode(card, target)
```

## Description

Checks whether the target Fusion Monster's material table includes a passcode that the announcing card does not already have. Returns false when no such name is available.

### Upstream source comment

```text
条件: 可以宣言融合素材的卡名
```


## Source

[`Rush/Utilities/RDCondition.lua:188`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L188)

```lua
function RushDuel.IsCanAnnounceFusionMaterialCode(card, target)
    local codes = RushDuel.GetAnnouncableFusionMaterialCodes(card, target)
    return #codes > 0
end
```
