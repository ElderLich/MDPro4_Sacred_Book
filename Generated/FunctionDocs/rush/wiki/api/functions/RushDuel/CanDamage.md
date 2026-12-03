# RushDuel.CanDamage

Alias: `RD.CanDamage`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CanDamage(desc, player, damage, break_effect)
```

## Description

Offers player the choice to deal a positive amount of effect damage to the opponent. An optional break occurs before damage. Returns the damage result or zero if declined.

### Upstream source comment

```text
可选操作: 伤害
```


## Source

[`Rush/Utilities/RDAction.lua:616`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L616)

```lua
function RushDuel.CanDamage(desc, player, damage, break_effect)
    if damage > 0 and Duel.SelectYesNo(player, desc) then
        if break_effect then
            Duel.BreakEffect()
        end
        return Duel.Damage(1 - player, damage, REASON_EFFECT)
    end
    return 0
end
```
