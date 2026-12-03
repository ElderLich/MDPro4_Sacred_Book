# RushDuel.OnlySpecialSummonByEffect

Alias: `RD.OnlySpecialSummonByEffect`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.OnlySpecialSummonByEffect(any card, any filter) -> any
```

## Description

Rush Duel helper declared in `RDBase.lua`. Its argument names are extracted from the pinned source; parameter and return types have not yet been reviewed.

### Upstream source comment

```text
创建效果: 这张卡不用某个效果不能特殊召唤
```

## Parameters

- `card` `any`: Type and behavior are not yet reviewed; see the source.
- `filter` `any`: Type and behavior are not yet reviewed; see the source.

## Returns

- `any`: Return contract has not been reviewed; inspect the source below.

## Source

`Rush/Utilities/RDBase.lua:103`

```lua
function RushDuel.OnlySpecialSummonByEffect(card, filter)
    local e1 = Effect.CreateEffect(card)
    e1:SetType(EFFECT_TYPE_SINGLE)
    e1:SetCode(EFFECT_SPSUMMON_CONDITION)
    e1:SetProperty(EFFECT_FLAG_CANNOT_DISABLE + EFFECT_FLAG_UNCOPYABLE)
    e1:SetValue(function (e, se, sp, st)
        return se and filter(e, se, sp, st)
    end)
    card:RegisterEffect(e1)
    return e1
end
```

## Used By

Generated from the local `Rush/Scripts/` folder and `rush_cards.cdb`.

- Detected in **8** indexed script(s).
- Search this function in the [Script Explorer](/tools/script-explorer?format=rush&mode=code&q=RushDuel.OnlySpecialSummonByEffect) with `RushDuel.OnlySpecialSummonByEffect`.

| Card | ID | Script | Detected Calls |
| --- | ---: | --- | ---: |
| Evil HERO Dark Gaia | `120311002` | [Rush/Scripts/c120311002.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120311002.lua) | 1 |
| Rising HERO Argent F | `120304043` | [Rush/Scripts/c120304043.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120304043.lua) | 1 |
| Isyria, Deity of the Monumenthes | `120300037` | [Rush/Scripts/c120300037.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120300037.lua) | 1 |
| Chaos Sentinel | `120277041` | [Rush/Scripts/c120277041.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120277041.lua) | 1 |
| Evil HERO Lightning Golem | `120311023` | [Rush/Scripts/c120311023.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120311023.lua) | 1 |
| Evil HERO Malicious Fiend | `120311024` | [Rush/Scripts/c120311024.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120311024.lua) | 1 |
| What Little the Blightblaze Leaves Behind | `120310046` | [Rush/Scripts/c120310046.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120310046.lua) | 1 |
| Evil HERO Inferno Wing | `120311022` | [Rush/Scripts/c120311022.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120311022.lua) | 1 |

## Script Examples

### Evil HERO Dark Gaia (`120311002`)

Source: [Rush/Scripts/c120311002.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120311002.lua)

```lua
	RD.AddFusionProcedure(c,cm.matfilter1,cm.matfilter2)
	--Special Summon Condition
	RD.OnlySpecialSummonByEffect(c,cm.splimit)
	--Base Atk
	local e1=Effect.CreateEffect(c)
```

### Rising HERO Argent F (`120304043`)

Source: [Rush/Scripts/c120304043.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120304043.lua)

```lua
	RD.AddFusionProcedure(c,list[1],cm.matfilter)
	--Special Summon Condition
	RD.OnlySpecialSummonByEffect(c,cm.splimit)
	--To Deck
	local e2=Effect.CreateEffect(c)
```

### Isyria, Deity of the Monumenthes (`120300037`)

Source: [Rush/Scripts/c120300037.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120300037.lua)

```lua
	RD.AddRitualProcedure(c)
	--Special Summon Condition
	RD.OnlySpecialSummonByEffect(c,cm.splimit)
	--Indes
	local e2=Effect.CreateEffect(c)
```
