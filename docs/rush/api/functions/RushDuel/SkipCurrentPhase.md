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

## Used By

[Explore 1 Rush card script referencing `RushDuel.SkipCurrentPhase`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.SkipCurrentPhase).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Neo-Spacian Grand Mole | `120306067` | [Rush/Scripts/c120306067.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120306067.lua) | 1 |

## Script Examples

### Neo-Spacian Grand Mole (`120306067`)

Source: [Rush/Scripts/c120306067.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120306067.lua)

```lua
				Duel.BreakEffect()
				RD.SendToHandAndExists(Group.FromCards(c,tc),e,tp,REASON_EFFECT)
				RD.SkipCurrentPhase()
			end
		end)
```
