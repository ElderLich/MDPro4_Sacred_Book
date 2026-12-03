# RushDuel.GetBaseAttackOnTribute

Alias: `RD.GetBaseAttackOnTribute`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.GetBaseAttackOnTribute(c)
```

## Description

Returns the card's printed ATK or its Maximum ATK if it is currently in Maximum Mode. Negative values count as zero.

### Upstream source comment

```text
获取被上级召唤解放时的基础攻击力
```


## Source

[`Rush/Utilities/RDFunction.lua:178`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFunction.lua#L178)

```lua
function RushDuel.GetBaseAttackOnTribute(c)
    local atk
    if RushDuel.IsMaximumMode(c) then
        atk = c.maximum_attack
    else
        atk = c:GetTextAttack()
    end
    return math.max(0, atk)
end
```
