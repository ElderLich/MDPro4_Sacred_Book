# RushDuel.Damage

Alias: `RD.Damage`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.Damage(player, damage)
```

## Description

Deals damage with REASON_EFFECT and returns Duel.Damage's result. Supply the player and amount explicitly, or let each omitted argument fall back to the current chain link's stored value.

### Upstream source comment

```text
对玩家效果: 伤害 - 结算
```


## Source

[`Rush/Utilities/RDTarget.lua:44`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDTarget.lua#L44)

```lua
function RushDuel.Damage(player, damage)
    local p, d = Duel.GetChainInfo(0, CHAININFO_TARGET_PLAYER, CHAININFO_TARGET_PARAM)
    return Duel.Damage(player or p, damage or d, REASON_EFFECT)
end
```
