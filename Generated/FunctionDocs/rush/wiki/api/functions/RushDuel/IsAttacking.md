# RushDuel.IsAttacking

Alias: `RD.IsAttacking`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsAttacking(effect)
```

## Description

Checks the turn player's FLAG_ATTACK_ANNOUNCED marker. The bootstrap sets this on attack declaration and gives it a Damage Step reset. The effect argument is unused.

### Upstream source comment

```text
条件: 处于攻击中
```


## Source

[`Rush/Utilities/RDCondition.lua:56`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L56)

```lua
function RushDuel.IsAttacking(effect)
    local player = Duel.GetTurnPlayer()
    return Duel.GetFlagEffect(player, FLAG_ATTACK_ANNOUNCED) ~= 0
end
```
