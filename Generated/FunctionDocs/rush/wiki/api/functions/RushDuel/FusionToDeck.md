# RushDuel.FusionToDeck

Alias: `RD.FusionToDeck`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.FusionToDeck(tp, mat)
```

## Description

Reveals hand and face-down Monster Zone materials to the opponent, then returns the group using the Deck shuffle sequence with the effect, material and Fusion reasons.

### Upstream source comment

```text
素材去向: 卡组
```


## Source

[`Rush/Utilities/RDFusion.lua:628`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L628)

```lua
function RushDuel.FusionToDeck(tp, mat)
    local g = mat:Filter(RushDuel.FusionConfirmFilter, nil)
    if #g > 0 then
        Duel.ConfirmCards(1 - tp, g)
    end
    Duel.SendtoDeck(mat, nil, SEQ_DECKSHUFFLE, REASON_EFFECT + REASON_MATERIAL + REASON_FUSION)
end
```
