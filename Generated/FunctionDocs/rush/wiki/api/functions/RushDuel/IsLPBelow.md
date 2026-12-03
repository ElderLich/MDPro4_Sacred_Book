# RushDuel.IsLPBelow

Alias: `RD.IsLPBelow`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsLPBelow(player, lp)
```

## Description

Returns true when the specified player's current LP is at most lp. Equality qualifies.

### Upstream source comment

```text
条件: 玩家的LP在 lp 以下
```


## Source

[`Rush/Utilities/RDCondition.lua:65`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L65)

```lua
function RushDuel.IsLPBelow(player, lp)
    return Duel.GetLP(player) <= lp
end
```
