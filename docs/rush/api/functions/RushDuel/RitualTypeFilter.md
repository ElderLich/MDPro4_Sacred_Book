# RushDuel.RitualTypeFilter

Alias: `RD.RitualTypeFilter`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.RitualTypeFilter(c, type)
```

## Description

Checks the candidate material's current Level or ATK, depending on the Ritual mode. Both original and current Level modes require Level 1 or higher, and both ATK modes require at least 1 ATK.

### Upstream source comment

```text
仪式召唤 - 类型素材过滤
```


## Source

[`Rush/Utilities/RDRitual.lua:59`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L59)

```lua
function RushDuel.RitualTypeFilter(c, type)
    if type == RITUAL_ORIGINAL_LEVEL_EQUAL or type == RITUAL_ORIGINAL_LEVEL_GREATER then
        return c:IsLevelAbove(1)
    elseif type == RITUAL_CURRENT_LEVEL_EQUAL or type == RITUAL_CURRENT_LEVEL_GREATER then
        return c:IsLevelAbove(1)
    elseif type == RITUAL_ORIGINAL_ATTACK_EQUAL or type == RITUAL_ORIGINAL_ATTACK_GREATER then
        return c:IsAttackAbove(1)
    elseif type == RITUAL_CURRENT_ATTACK_EQUAL or type == RITUAL_CURRENT_ATTACK_GREATER then
        return c:IsAttackAbove(1)
    end
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.RitualMaterialFilter`](/rush/api/functions/RushDuel/RitualMaterialFilter).

```lua
return RushDuel.RitualTypeFilter(c, type) and (not filter or filter(c)) and (not e or not c:IsImmuneToEffect(e))
```

[Read the call in RDRitual.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L130)
