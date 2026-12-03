# RushDuel.IsLPBelowOpponent

Alias: `RD.IsLPBelowOpponent`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsLPBelowOpponent(player, lp)
```

## Description

Checks whether the player's LP is at least lp points below the opponent's. The default margin is zero, so a tie qualifies when lp is omitted.

### Upstream source comment

```text
条件: 玩家的LP比对方少 lp 以上
```


## Source

[`Rush/Utilities/RDCondition.lua:69`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L69)

```lua
function RushDuel.IsLPBelowOpponent(player, lp)
    return Duel.GetLP(player) <= Duel.GetLP(1 - player) - (lp or 0)
end
```
