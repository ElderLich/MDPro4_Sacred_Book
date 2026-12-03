# RushDuel.TargetRecover

Alias: `RD.TargetRecover`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.TargetRecover(player, recover)
```

## Description

Stores the recipient and LP amount on the current chain link, and declares CATEGORY_RECOVER in the operation information. Call RD.Recover() during resolution to use those values.

### Upstream source comment

```text
对玩家效果: 恢复 - 对象
```


## Source

[`Rush/Utilities/RDTarget.lua:11`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDTarget.lua#L11)

```lua
function RushDuel.TargetRecover(player, recover)
    Duel.SetTargetPlayer(player)
    Duel.SetTargetParam(recover)
    Duel.SetOperationInfo(0, CATEGORY_RECOVER, nil, 0, player, recover)
end
```
