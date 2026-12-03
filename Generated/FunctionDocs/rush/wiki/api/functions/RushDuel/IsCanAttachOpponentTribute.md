# RushDuel.IsCanAttachOpponentTribute

Alias: `RD.IsCanAttachOpponentTribute`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsCanAttachOpponentTribute(card, player, flag)
```

## Description

Checks the proposed monster for EFFECT_UNRELEASABLE_SUM and for a previous grant recorded with flag. It rejects the player if both the single- and double-Tribute restrictions are active.

### Upstream source comment

```text
条件: 可否赋予效果 - 使用对方的怪兽解放
```


## Source

[`Rush/Utilities/RDCondition.lua:303`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L303)

```lua
function RushDuel.IsCanAttachOpponentTribute(card, player, flag)
    if Duel.IsPlayerAffectedByEffect(player, EFFECT_CANNOT_SINGLE_TRIBUTE) and Duel.IsPlayerAffectedByEffect(player, EFFECT_CANNOT_DOUBLE_TRIBUTE) then
        return false
    end
    return not card:IsHasEffect(EFFECT_UNRELEASABLE_SUM) and card:GetFlagEffect(flag) == 0
end
```
