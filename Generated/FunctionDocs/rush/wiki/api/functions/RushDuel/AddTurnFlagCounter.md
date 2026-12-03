# RushDuel.AddTurnFlagCounter

Alias: `RD.AddTurnFlagCounter`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AddTurnFlagCounter(player, code)
```

## Description

Records one more occurrence under the player's flag code, starting at one on the first call. The flag expires in the End Phase.

### Upstream source comment

```text
添加以回合为基础的标记计数器
```


## Source

[`Rush/Utilities/RDFunction.lua:251`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFunction.lua#L251)

```lua
function RushDuel.AddTurnFlagCounter(player, code)
    local counter = Duel.GetFlagEffectLabel(player, code)
    if not counter then
        Duel.RegisterFlagEffect(player, code, RESET_PHASE + PHASE_END, 0, 1, 1)
    else
        Duel.SetFlagEffectLabel(player, code, counter + 1)
    end
end
```
