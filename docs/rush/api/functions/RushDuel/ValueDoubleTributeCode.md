# RushDuel.ValueDoubleTributeCode

Alias: `RD.ValueDoubleTributeCode`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.ValueDoubleTributeCode(code, ignore)
```

## Description

Builds a double-Tribute value callback for a monster with the specified passcode. The optional ignore flag allows an existing grant to be skipped when testing a later grant for duplication.

### Upstream source comment

```text
效果值: 双重解放 卡名
```


## Source

[`Rush/Utilities/RDValue.lua:61`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDValue.lua#L61)

```lua
function RushDuel.ValueDoubleTributeCode(code, ignore)
    return RushDuel.ValueDoubleTributeMix(ignore, code, nil, nil, nil, nil, nil, nil)
end
```

## Used By

[Explore 4 Rush card scripts referencing `RushDuel.ValueDoubleTributeCode`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.ValueDoubleTributeCode).

::: details Browse 4 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Cosmo Predictor | `120236001` | [Rush/Scripts/c120236001.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120236001.lua) | 1 |
| OuTerverSe Sylphy Seyfert | `120290007` | [Rush/Scripts/c120290007.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120290007.lua) | 1 |
| Chaos Coolstars | `120277004` | [Rush/Scripts/c120277004.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120277004.lua) | 2 |
| OuTerverSe Needle Maker | `120290005` | [Rush/Scripts/c120290005.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120290005.lua) | 1 |

:::

## Script Examples

### Cosmo Predictor (`120236001`)

Source: [Rush/Scripts/c120236001.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120236001.lua)

```lua
end
--To Hand
cm.trival=RD.ValueDoubleTributeCode(list[1])
function cm.thfilter(c)
	return c:IsLevel(8) and c:IsRace(RACE_GALAXY) and c:IsAbleToHand()
```

### OuTerverSe Sylphy Seyfert (`120290007`)

Source: [Rush/Scripts/c120290007.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120290007.lua)

```lua
end
--Change Race
cm.trival=RD.ValueDoubleTributeCode(list[2])
function cm.condition(e,tp,eg,ep,ev,re,r,rp)
	return RD.IsCanChangeRace(e:GetHandler(),RACE_GALAXY)
```

### Chaos Coolstars (`120277004`)

Source: [Rush/Scripts/c120277004.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120277004.lua)

```lua
end
--Draw
cm.trival1=RD.ValueDoubleTributeCode(list[1])
cm.trival2=RD.ValueDoubleTributeCode(list[2])
function cm.costfilter(c)
```
