# RushDuel.GetTurnFlagCounter

Alias: `RD.GetTurnFlagCounter`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.GetTurnFlagCounter(player, code)
```

## Description

Reads the count stored in the player's flag label for code and returns zero if no count has been recorded.

### Upstream source comment

```text
获取以回合为基础的标记计数器
```


## Source

[`Rush/Utilities/RDFunction.lua:261`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFunction.lua#L261)

```lua
function RushDuel.GetTurnFlagCounter(player, code)
    local counter = Duel.GetFlagEffectLabel(player, code)
    if not counter then
        return 0
    else
        return counter
    end
end
```
