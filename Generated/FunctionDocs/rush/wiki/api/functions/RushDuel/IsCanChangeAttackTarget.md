# RushDuel.IsCanChangeAttackTarget

Alias: `RD.IsCanChangeAttackTarget`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsCanChangeAttackTarget(card)
```

## Description

Returns true when GetAttackableTarget() contains more than one card, allowing a different attack target to be chosen.

### Upstream source comment

```text
条件: 可以改变攻击对象
```


## Source

[`Rush/Utilities/RDCondition.lua:398`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L398)

```lua
function RushDuel.IsCanChangeAttackTarget(card)
    local g = card:GetAttackableTarget()
    return #g > 1
end
```
