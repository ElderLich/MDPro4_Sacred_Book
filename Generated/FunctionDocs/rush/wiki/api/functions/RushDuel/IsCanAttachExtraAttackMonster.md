# RushDuel.IsCanAttachExtraAttackMonster

Alias: `RD.IsCanAttachExtraAttackMonster`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsCanAttachExtraAttackMonster(card, value)
```

## Description

Checks the attack ban and existing monster-only extra-attack grants. It returns false when a labeled EFFECT_EXTRA_ATTACK_MONSTER value already allows at least the proposed number.

### Upstream source comment

```text
条件: 可否赋予效果 - 多次攻击 (怪兽限定)
```


## Source

[`Rush/Utilities/RDCondition.lua:264`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L264)

```lua
function RushDuel.IsCanAttachExtraAttackMonster(card, value)
    if not RushDuel.IsCanAttack(card) then
        return false
    end
    local values = RushDuel.GetEffectValues(card, EFFECT_EXTRA_ATTACK_MONSTER)
    for _, val in ipairs(values) do
        if val >= value then
            return false
        end
    end
    return true
end
```
