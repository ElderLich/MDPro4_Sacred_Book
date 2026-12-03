# RushDuel.IsCanBeRitualMaterial

Alias: `RD.IsCanBeRitualMaterial`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsCanBeRitualMaterial(c, rc)
```

## Description

Checks the core's Ritual Material permission for cards in the hand, Deck or field. In every location it also rejects an explicit EFFECT_CANNOT_BE_RITUAL_MATERIAL whose value is 1 or whose callback forbids the Ritual Summon.

### Upstream source comment

```text
仪式召唤 - 可以作为仪式素材
```


## Source

[`Rush/Utilities/RDRitual.lua:112`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L112)

```lua
function RushDuel.IsCanBeRitualMaterial(c, rc)
    if c:IsLocation(LOCATION_HAND + LOCATION_DECK + LOCATION_ONFIELD) and not c:IsCanBeRitualMaterial(rc) then
        return false
    end
    local effects = {c:IsHasEffect(EFFECT_CANNOT_BE_RITUAL_MATERIAL)}
    for i, e in ipairs(effects) do
        local value = e:GetValue()
        if value == 1 then
            return false
        elseif type(value) == "function" and value(e, c, SUMMON_TYPE_RITUAL) then
            return false
        end
    end
    return true
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.GetRitualMaterial`](/rush/api/functions/RushDuel/GetRitualMaterial).

```lua
local mg = mat:Filter(RushDuel.IsCanBeRitualMaterial, rc, rc)
```

[Read the call in RDRitual.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L148)
