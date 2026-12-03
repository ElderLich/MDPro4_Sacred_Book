# RushDuel.RitualMaterialFilter

Alias: `RD.RitualMaterialFilter`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.RitualMaterialFilter(c, type, filter, e)
```

## Description

Returns whether the card has positive Level or ATK as required by the mode, passes the optional filter(c) and is susceptible to the supplied effect.

### Upstream source comment

```text
仪式召唤 - 素材过滤
```


## Source

[`Rush/Utilities/RDRitual.lua:129`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L129)

```lua
function RushDuel.RitualMaterialFilter(c, type, filter, e)
    return RushDuel.RitualTypeFilter(c, type) and (not filter or filter(c)) and (not e or not c:IsImmuneToEffect(e))
end
```
