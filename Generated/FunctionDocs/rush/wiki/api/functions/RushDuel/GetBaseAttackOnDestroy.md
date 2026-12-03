# RushDuel.GetBaseAttackOnDestroy

Alias: `RD.GetBaseAttackOnDestroy`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.GetBaseAttackOnDestroy(c)
```

## Description

Returns Maximum ATK when the card was destroyed in Maximum Mode. Otherwise returns its printed ATK, with a minimum of zero.

### Upstream source comment

```text
获取被破坏时的基础攻击力
```


## Source

[`Rush/Utilities/RDFunction.lua:189`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFunction.lua#L189)

```lua
function RushDuel.GetBaseAttackOnDestroy(c)
    local atk
    if RushDuel.IsPreviousMaximumMode(c) and c:IsReason(REASON_DESTROY) then
        atk = c.maximum_attack
    else
        atk = c:GetTextAttack()
    end
    return math.max(0, atk)
end
```
