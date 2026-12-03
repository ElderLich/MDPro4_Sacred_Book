# RushDuel.GetBaseDefenseOnDestroy

Alias: `RD.GetBaseDefenseOnDestroy`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.GetBaseDefenseOnDestroy(any c) -> any
```

## Description

Rush Duel helper declared in `RDFunction.lua`. Its argument names are extracted from the pinned source; parameter and return types have not yet been reviewed.

### Upstream source comment

```text
获取被破坏时的基础守备力
```

## Parameters

- `c` `any`: Type and behavior are not yet reviewed; see the source.

## Returns

- `any`: Return contract has not been reviewed; inspect the source below.

## Source

`Rush/Utilities/RDFunction.lua:199`

```lua
function RushDuel.GetBaseDefenseOnDestroy(c)
    local def
    if RushDuel.IsPreviousMaximumMode(c) and c:IsReason(REASON_DESTROY) then
        def = 0
    else
        def = c:GetTextDefense()
    end
    return math.max(0, def)
end
```

## Used By

Generated from the local `Rush/Scripts/` folder and `rush_cards.cdb`.

- Detected in **1** indexed script(s).
- Search this function in the [Script Explorer](/tools/script-explorer?format=rush&mode=code&q=RushDuel.GetBaseDefenseOnDestroy) with `RushDuel.GetBaseDefenseOnDestroy`.

| Card | ID | Script | Detected Calls |
| --- | ---: | --- | ---: |
| Evil HERO Inferno Wing | `120311022` | [Rush/Scripts/c120311022.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120311022.lua) | 1 |

## Script Examples

### Evil HERO Inferno Wing (`120311022`)

Source: [Rush/Scripts/c120311022.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120311022.lua)

```lua
	if tc then
		local atk=RD.GetBaseAttackOnDestroy(tc)
		local def=RD.GetBaseDefenseOnDestroy(tc)
		local dam=math.max(atk,def)
		Duel.Hint(HINT_CARD,0,m)
```
