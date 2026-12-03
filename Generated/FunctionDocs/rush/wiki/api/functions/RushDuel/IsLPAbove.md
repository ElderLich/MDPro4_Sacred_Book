# RushDuel.IsLPAbove

Alias: `RD.IsLPAbove`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsLPAbove(player, lp)
```

## Description

Returns true when the specified player's current LP is at least lp. Equality qualifies.

### Upstream source comment

```text
条件: 玩家的LP在 lp 以上
```


## Source

[`Rush/Utilities/RDCondition.lua:61`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L61)

```lua
function RushDuel.IsLPAbove(player, lp)
    return Duel.GetLP(player) >= lp
end
```
