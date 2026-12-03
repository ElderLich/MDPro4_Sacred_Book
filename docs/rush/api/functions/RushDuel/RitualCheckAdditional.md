# RushDuel.RitualCheckAdditional

Alias: `RD.RitualCheckAdditional`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.RitualCheckAdditional(rc, type)
```

## Description

Builds a partial-selection predicate. For exact totals it rejects groups already over the threshold. For at-least totals it tests the sum without the newly considered card, and also honors any additional group check.

### Upstream source comment

```text
仪式召唤 - 素材不能超过必要的数量
```


## Source

[`Rush/Utilities/RDRitual.lua:176`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L176)

::: details Read the full Lua implementation

```lua
function RushDuel.RitualCheckAdditional(rc, type)
    local value = RushDuel.GetRitualTypeValue(rc, type)
    local getter = RushDuel.GetRitualMaterialGetter(type)
    if type == RITUAL_ORIGINAL_LEVEL_EQUAL or type == RITUAL_CURRENT_LEVEL_EQUAL or type == RITUAL_ORIGINAL_ATTACK_EQUAL or type == RITUAL_CURRENT_ATTACK_EQUAL then
        return function(g)
            return (not Auxiliary.RGCheckAdditional or Auxiliary.RGCheckAdditional(g)) and g:GetSum(getter, rc) <= value
        end
    elseif type == RITUAL_ORIGINAL_LEVEL_GREATER or type == RITUAL_CURRENT_LEVEL_GREATER or type == RITUAL_ORIGINAL_ATTACK_GREATER or type == RITUAL_CURRENT_ATTACK_GREATER then
        return function(g, ec)
            if ec then
                return (not Auxiliary.RGCheckAdditional or Auxiliary.RGCheckAdditional(g, ec)) and g:GetSum(getter, rc) - getter(ec, rc) <= value
            else
                return not Auxiliary.RGCheckAdditional or Auxiliary.RGCheckAdditional(g)
            end
        end
    end
end
```

:::

## Used By

The Rush library uses this helper inside [`RushDuel.CheckRitualMaterial`](/rush/api/functions/RushDuel/CheckRitualMaterial).

```lua
Auxiliary.GCheckAdditional = RushDuel.RitualCheckAdditional(rc, type)
```

[Read the call in RDRitual.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L158)

Also used by [`RushDuel.SelectRitualMaterial`](/rush/api/functions/RushDuel/SelectRitualMaterial).
