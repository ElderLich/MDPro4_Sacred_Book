# RushDuel.FusionToGrave

Alias: `RD.FusionToGrave`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.FusionToGrave(tp, mat)
```

## Description

Sends the selected group to the GY with the effect, material and Fusion reasons. Pass this as the material-movement callback of a Fusion effect.

### Upstream source comment

```text
素材去向: 墓地
```


## Source

[`Rush/Utilities/RDFusion.lua:624`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L624)

```lua
function RushDuel.FusionToGrave(tp, mat)
    Duel.SendtoGrave(mat, REASON_EFFECT + REASON_MATERIAL + REASON_FUSION)
end
```
