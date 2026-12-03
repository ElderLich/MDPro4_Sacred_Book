# RushDuel.CreateOnlyThisAttackEffect

Alias: `RD.CreateOnlyThisAttackEffect`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CreateOnlyThisAttackEffect(e, code, player, s_range, o_range, reset)
```

## Description

Uses the source effect's handler as the only monster allowed to declare attacks among monsters in the specified location ranges until reset.

### Upstream source comment

```text
创建限制: 只能用这张卡进行攻击
```


## Source

[`Rush/Utilities/RDLimit.lua:248`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDLimit.lua#L248)

```lua
function RushDuel.CreateOnlyThisAttackEffect(e, code, player, s_range, o_range, reset)
    RushDuel.CreateOnlyThatAttackEffect(e, e:GetHandler(), code, player, s_range, o_range, reset)
end
```
