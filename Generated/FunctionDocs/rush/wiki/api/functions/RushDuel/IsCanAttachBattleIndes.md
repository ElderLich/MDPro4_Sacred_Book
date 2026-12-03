# RushDuel.IsCanAttachBattleIndes

Alias: `RD.IsCanAttachBattleIndes`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsCanAttachBattleIndes(card, value)
```

## Description

Looks for a Rush-labeled battle-destruction protection whose value is exactly 1. Such a blanket grant prevents another attachment. The supplied value is unused.

### Upstream source comment

```text
条件: 可否赋予效果 - 战斗破坏抗性
```


## Source

[`Rush/Utilities/RDCondition.lua:310`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L310)

```lua
function RushDuel.IsCanAttachBattleIndes(card, value)
    local values = RushDuel.GetEffectValues(card, EFFECT_INDESTRUCTABLE_BATTLE)
    for _, val in ipairs(values) do
        if val == 1 then
            return false
        end
    end
    return true
end
```
