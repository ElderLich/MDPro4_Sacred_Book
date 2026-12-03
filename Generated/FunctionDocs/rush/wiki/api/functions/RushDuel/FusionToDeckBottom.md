# RushDuel.FusionToDeckBottom

Alias: `RD.FusionToDeckBottom`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.FusionToDeckBottom(tp, mat)
```

## Description

Reveals hand and face-down Monster Zone materials, then calls the Deck-bottom placement helper with the effect, material and Fusion reasons.

### Upstream source comment

```text
素材去向: 卡组下面
```


## Source

[`Rush/Utilities/RDFusion.lua:636`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L636)

```lua
function RushDuel.FusionToDeckBottom(tp, mat)
    local g = mat:Filter(RushDuel.FusionConfirmFilter, nil)
    if #g > 0 then
        Duel.ConfirmCards(1 - tp, g)
    end
    Auxiliary.PlaceCardsOnDeckBottom(tp, mat, REASON_EFFECT + REASON_MATERIAL + REASON_FUSION)
end
```
