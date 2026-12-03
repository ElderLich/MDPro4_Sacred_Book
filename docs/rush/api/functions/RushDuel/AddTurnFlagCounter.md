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

## Used By

[Explore 1 Rush card script referencing `RushDuel.AddTurnFlagCounter`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.AddTurnFlagCounter).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Red-Eyes Mars Dragon](/examples/rush-cards/120306034) | `120306034` | [Rush/Scripts/c120306034.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120306034.lua) | 1 |

## Script Examples

### Red-Eyes Mars Dragon (`120306034`)

Source: [Rush/Scripts/c120306034.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120306034.lua)

```lua
function cm.count(e,tp,eg,ep,ev,re,r,rp)
	if ep==tp and re:IsHasType(EFFECT_TYPE_ACTIVATE) and re:GetHandler():IsCode(list[2]) then
		RD.AddTurnFlagCounter(tp,m)
	end
end
```
