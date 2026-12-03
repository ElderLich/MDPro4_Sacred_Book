# RushDuel.GetRitualTypeValue

Alias: `RD.GetRitualTypeValue`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.GetRitualTypeValue(c, type)
```

## Description

Returns the Ritual Monster's required total for the chosen mode. The threshold comes from its original Level, current Level, base ATK or current ATK. The equal-or-greater comparison is applied by the group checker.

### Upstream source comment

```text
仪式召唤 - 数值合计参考
```


## Source

[`Rush/Utilities/RDRitual.lua:71`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L71)

```lua
function RushDuel.GetRitualTypeValue(c, type)
    if type == RITUAL_ORIGINAL_LEVEL_EQUAL or type == RITUAL_ORIGINAL_LEVEL_GREATER then
        return c:GetOriginalLevel()
    elseif type == RITUAL_CURRENT_LEVEL_EQUAL or type == RITUAL_CURRENT_LEVEL_GREATER then
        return c:GetLevel()
    elseif type == RITUAL_ORIGINAL_ATTACK_EQUAL or type == RITUAL_ORIGINAL_ATTACK_GREATER then
        return c:GetBaseAttack()
    elseif type == RITUAL_CURRENT_ATTACK_EQUAL or type == RITUAL_CURRENT_ATTACK_GREATER then
        return c:GetAttack()
    end
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.RitualSpecialSummonFilter`](/rush/api/functions/RushDuel/RitualSpecialSummonFilter).

```lua
and RushDuel.GetRitualTypeValue(c, type) > 0
```

[Read the call in RDRitual.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L140)

Also used by [`RushDuel.GetRitualMaterial`](/rush/api/functions/RushDuel/GetRitualMaterial), [`RushDuel.RitualCheckAdditional`](/rush/api/functions/RushDuel/RitualCheckAdditional), [`RushDuel.RitualChecker`](/rush/api/functions/RushDuel/RitualChecker).
