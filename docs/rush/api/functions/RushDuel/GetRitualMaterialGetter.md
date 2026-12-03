# RushDuel.GetRitualMaterialGetter

Alias: `RD.GetRitualMaterialGetter`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.GetRitualMaterialGetter(type)
```

## Description

Returns the partial-group scoring function for the Ritual mode. Level modes use the smaller applicable Ritual Level and ATK modes use capped current ATK.

### Upstream source comment

```text
仪式召唤 - 素材数值参考
```


## Source

[`Rush/Utilities/RDRitual.lua:83`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L83)

```lua
function RushDuel.GetRitualMaterialGetter(type)
    if type == RITUAL_ORIGINAL_LEVEL_EQUAL or type == RITUAL_ORIGINAL_LEVEL_GREATER or type == RITUAL_CURRENT_LEVEL_EQUAL or type == RITUAL_CURRENT_LEVEL_GREATER then
        return RushDuel.RitualCheckAdditionalLevel
    elseif type == RITUAL_ORIGINAL_ATTACK_EQUAL or type == RITUAL_ORIGINAL_ATTACK_GREATER or type == RITUAL_CURRENT_ATTACK_EQUAL or type == RITUAL_CURRENT_ATTACK_GREATER then
        return RushDuel.RitualCheckAdditionalAttack
    end
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.RitualCheckAdditional`](/rush/api/functions/RushDuel/RitualCheckAdditional).

```lua
local getter = RushDuel.GetRitualMaterialGetter(type)
```

[Read the call in RDRitual.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L178)
