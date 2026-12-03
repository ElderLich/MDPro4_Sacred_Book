# RushDuel.SkipCurrentPhase

Alias: `RD.SkipCurrentPhase`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SkipCurrentPhase()
```

## Description

Skips the turn player's current phase once. Skipping either Main Phase also sets FLAG_SKIP_MAIN_PHASE until the End Phase so Rush effects can check it.

### Upstream source comment

```text
操作: 结束当前阶段
```


## Source

[`Rush/Utilities/RDAction.lua:560`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L560)

```lua
function RushDuel.SkipCurrentPhase()
    local player = Duel.GetTurnPlayer()
    local phase = Duel.GetCurrentPhase()
    Duel.SkipPhase(player, phase, RESET_PHASE + PHASE_END, 1)
    if phase == PHASE_MAIN1 or phase == PHASE_MAIN2 then
        Duel.RegisterFlagEffect(player, FLAG_SKIP_MAIN_PHASE, RESET_PHASE + PHASE_END, 0, 1)
    end
end
```
