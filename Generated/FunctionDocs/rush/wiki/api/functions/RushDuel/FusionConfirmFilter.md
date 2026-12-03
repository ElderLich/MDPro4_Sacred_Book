# RushDuel.FusionConfirmFilter

Alias: `RD.FusionConfirmFilter`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.FusionConfirmFilter(c)
```

## Description

Identifies cards in hand and face-down cards in a Monster Zone so the effect can reveal them to the opponent before returning them to the Deck.

### Upstream source comment

```text
需要给对方确认的素材
```


## Source

[`Rush/Utilities/RDFusion.lua:620`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L620)

```lua
function RushDuel.FusionConfirmFilter(c)
    return c:IsLocation(LOCATION_HAND) or (c:IsLocation(LOCATION_MZONE) and c:IsFacedown())
end
```
