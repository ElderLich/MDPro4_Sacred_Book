# RushDuel.IsPlayerNoActivateInThisTurn

Alias: `RD.IsPlayerNoActivateInThisTurn`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsPlayerNoActivateInThisTurn(player, code)
```

## Description

Returns true when the player's Rush activation table has no entry for the given passcode. The rule module records the handler's current code during chain solving and clears the table at the start of the Draw Phase.

### Upstream source comment

```text
条件: 玩家在这个回合没有发动过特定卡名的效果
```


## Source

[`Rush/Utilities/RDCondition.lua:81`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L81)

```lua
function RushDuel.IsPlayerNoActivateInThisTurn(player, code)
    local codes = RushDuel.ActivateCodes[player + 1] or {}
    return not codes[code]
end
```
