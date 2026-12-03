# RushDuel.OnlySpecialSummonByEffect

Alias: `RD.OnlySpecialSummonByEffect`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.OnlySpecialSummonByEffect(card, filter)
```

## Description

Registers and returns a Special Summon condition requiring a summoning effect. The filter receives the restriction effect, summoning effect, summoning player, and Summon type.

### Upstream source comment

```text
创建效果: 这张卡不用某个效果不能特殊召唤
```


## Source

[`Rush/Utilities/RDBase.lua:103`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDBase.lua#L103)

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

[Explore 8 Rush card scripts referencing `RushDuel.OnlySpecialSummonByEffect`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.OnlySpecialSummonByEffect).

::: details Browse 8 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Evil HERO Dark Gaia | `120311002` | [Rush/Scripts/c120311002.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120311002.lua) | 1 |
| Rising HERO Argent F | `120304043` | [Rush/Scripts/c120304043.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120304043.lua) | 1 |
| Isyria, Deity of the Monumenthes | `120300037` | [Rush/Scripts/c120300037.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120300037.lua) | 1 |
| Chaos Sentinel | `120277041` | [Rush/Scripts/c120277041.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120277041.lua) | 1 |
| Evil HERO Lightning Golem | `120311023` | [Rush/Scripts/c120311023.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120311023.lua) | 1 |
| Evil HERO Malicious Fiend | `120311024` | [Rush/Scripts/c120311024.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120311024.lua) | 1 |
| Evil HERO Inferno Wing | `120311022` | [Rush/Scripts/c120311022.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120311022.lua) | 1 |
| What Little the Blightblaze Leaves Behind | `120310046` | [Rush/Scripts/c120310046.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120310046.lua) | 1 |

:::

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
