# RushDuel.ChangeAttackTarget

Alias: `RD.ChangeAttackTarget`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.ChangeAttackTarget(card, player, target)
```

## Description

Lets player select a monster from card's attackable targets. Returns true for the original target, the result of changing to a different target, or nil if no card is selected.

### Upstream source comment

```text
操作: 改变攻击对象
```


## Source

[`Rush/Utilities/RDAction.lua:552`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L552)

```lua
function RushDuel.ChangeAttackTarget(card, player, target)
    local g = card:GetAttackableTarget()
    Duel.Hint(HINT_SELECTMSG, player, HINTMSG_ATTACKTARGET)
    local sg = g:Select(player, 1, 1, nil)
    local tc = sg:GetFirst()
    return tc and (tc == target or Duel.ChangeAttackTarget(tc))
end
```
