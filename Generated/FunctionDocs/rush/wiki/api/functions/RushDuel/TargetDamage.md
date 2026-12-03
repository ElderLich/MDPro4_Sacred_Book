# RushDuel.TargetDamage

Alias: `RD.TargetDamage`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.TargetDamage(player, damage)
```

## Description

Stores the player and damage amount on the current chain link and declares CATEGORY_DAMAGE. RD.Damage() later reads them when its arguments are omitted.

### Upstream source comment

```text
对玩家效果: 伤害 - 对象
```


## Source

[`Rush/Utilities/RDTarget.lua:17`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDTarget.lua#L17)

```lua
function RushDuel.TargetDamage(player, damage)
    Duel.SetTargetPlayer(player)
    Duel.SetTargetParam(damage)
    Duel.SetOperationInfo(0, CATEGORY_DAMAGE, nil, 0, player, damage)
end
```
