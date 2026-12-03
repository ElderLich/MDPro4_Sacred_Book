# RushDuel.RitualChecker

Alias: `RD.RitualChecker`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.RitualChecker(mg, rc, tp, type, gc)
```

## Description

Validates a complete group against the required card, group predicates and summon-zone check, then tests its Ritual Levels or current ATK against the required exact or at-least total.

### Upstream source comment

```text
仪式召唤 - 仪式素材检测
```


## Source

[`Rush/Utilities/RDRitual.lua:194`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L194)

::: details Read the full Lua implementation

```lua
function RushDuel.RitualChecker(mg, rc, tp, type, gc)
    if gc and not mg:IsContains(gc) then
        return false
    elseif rc.mat_group_check and not rc.mat_group_check(mg, tp) then
        return false
    elseif RushDuel.RitualExtraChecker and not RushDuel.RitualExtraChecker(mg, tp, rc) then
        return false
    elseif Auxiliary.RCheckAdditional and not Auxiliary.RCheckAdditional(tp, mg, rc) then
        return false
    else
        local value = RushDuel.GetRitualTypeValue(rc, type)
        if type == RITUAL_ORIGINAL_LEVEL_EQUAL or type == RITUAL_CURRENT_LEVEL_EQUAL then
            return mg:CheckWithSumEqual(Card.GetRitualLevel, value, #mg, #mg, rc)
        elseif type == RITUAL_ORIGINAL_LEVEL_GREATER or type == RITUAL_CURRENT_LEVEL_GREATER then
            Duel.SetSelectedCard(mg)
            return mg:CheckWithSumGreater(Card.GetRitualLevel, value, rc)
        elseif type == RITUAL_ORIGINAL_ATTACK_EQUAL or type == RITUAL_CURRENT_ATTACK_EQUAL then
            return mg:CheckWithSumEqual(Card.GetAttack, value, #mg, #mg, rc)
        elseif type == RITUAL_ORIGINAL_ATTACK_GREATER or type == RITUAL_CURRENT_ATTACK_GREATER then
            Duel.SetSelectedCard(mg)
            return mg:CheckWithSumGreater(Card.GetAttack, value, rc)
        end
    end
    return false
end
```

:::

## Used By

The Rush library uses this helper inside [`RushDuel.CheckRitualMaterial`](/rush/api/functions/RushDuel/CheckRitualMaterial).

```lua
local res = mg:CheckSubGroup(RushDuel.RitualChecker, minc, maxc, rc, tp, type, gc)
```

[Read the call in RDRitual.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L161)

Also used by [`RushDuel.SelectRitualMaterial`](/rush/api/functions/RushDuel/SelectRitualMaterial).
