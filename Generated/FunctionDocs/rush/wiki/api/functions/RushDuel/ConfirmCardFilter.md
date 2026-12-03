# RushDuel.ConfirmCardFilter

Alias: `RD.ConfirmCardFilter`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.ConfirmCardFilter(c)
```

## Description

Identifies materials to reveal to the opponent before movement. Accepts any card in hand and any face-down card in a Monster Zone.

### Upstream source comment

```text
仪式召唤 - 确认素材过滤
```


## Source

[`Rush/Utilities/RDRitual.lua:220`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L220)

```lua
function RushDuel.ConfirmCardFilter(c)
    return c:IsLocation(LOCATION_HAND) or (c:IsLocation(LOCATION_MZONE) and c:IsFacedown())
end
```
