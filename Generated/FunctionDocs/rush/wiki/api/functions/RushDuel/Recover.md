# RushDuel.Recover

Alias: `RD.Recover`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.Recover(player, recover)
```

## Description

Applies LP recovery with REASON_EFFECT and returns Duel.Recover's result. Each omitted argument defaults independently to the target player or amount recorded on the chain link.

### Upstream source comment

```text
对玩家效果: 恢复 - 结算
```


## Source

[`Rush/Utilities/RDTarget.lua:39`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDTarget.lua#L39)

```lua
function RushDuel.Recover(player, recover)
    local p, d = Duel.GetChainInfo(0, CHAININFO_TARGET_PLAYER, CHAININFO_TARGET_PARAM)
    return Duel.Recover(player or p, recover or d, REASON_EFFECT)
end
```
