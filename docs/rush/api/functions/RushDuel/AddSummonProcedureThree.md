# RushDuel.AddSummonProcedureThree

Alias: `RD.AddSummonProcedureThree`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AddSummonProcedureThree(card, desc, condition, filter, operation)
```

## Description

Registers and returns a three-Tribute procedure with optional condition, Tribute filter and follow-up operation. Marks the card as eligible for triple-Tribute helpers if its script has not already set that flag.

### Upstream source comment

```text
添加解放3只的妥协召唤手续
```


## Source

[`Rush/Utilities/RDSummon.lua:116`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L116)

::: details Read the full Lua implementation

```lua
function RushDuel.AddSummonProcedureThree(card, desc, condition, filter, operation)
    local e1 = Effect.CreateEffect(card)
    e1:SetDescription(desc)
    e1:SetType(EFFECT_TYPE_SINGLE)
    e1:SetCode(EFFECT_SUMMON_PROC)
    e1:SetProperty(EFFECT_FLAG_CANNOT_DISABLE + EFFECT_FLAG_UNCOPYABLE)
    e1:SetCondition(RushDuel.SummonProcedureConditionThree(filter, condition))
    e1:SetOperation(RushDuel.SummonProcedureOperationThree(filter, operation))
    e1:SetValue(SUMMON_TYPE_ADVANCE + SUMMON_VALUE_THREE + SUMMON_VALUE_SELF)
    card:RegisterEffect(e1)
    local mt = getmetatable(card)
    if mt.is_can_triple_tribute == nil then
        mt.is_can_triple_tribute = true
    end
    return e1
end
```

:::

## Used By

[Explore 8 Rush card scripts referencing `RushDuel.AddSummonProcedureThree`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.AddSummonProcedureThree).

::: details Browse 8 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Galactica Supreme Oblivion | `120245003` | [Rush/Scripts/c120245003.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120245003.lua) | 1 |
| Voidvelg Divine Requiem | `120109037` | [Rush/Scripts/c120109037.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120109037.lua) | 1 |
| Darkness Transam Crisis | `120253004` | [Rush/Scripts/c120253004.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120253004.lua) | 7 |
| Transam Prime Armor Nova | `120257008` | [Rush/Scripts/c120257008.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120257008.lua) | 1 |
| God Maju Garzett | `120261043` | [Rush/Scripts/c120261043.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120261043.lua) | 1 |
| Magnet Citadel Jar | `120260027` | [Rush/Scripts/c120260027.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120260027.lua) | 1 |
| Beast King Barbaros | `120300000` | [Rush/Scripts/c120300000.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120300000.lua) | 1 |
| Gilford the Lightning | `120235000` | [Rush/Scripts/c120235000.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120235000.lua) | 1 |

:::

## Script Examples

### Galactica Supreme Oblivion (`120245003`)

Source: [Rush/Scripts/c120245003.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120245003.lua)

```lua
function cm.initial_effect(c)
	--Summon Procedure
	RD.AddSummonProcedureThree(c,aux.Stringid(m,0))
	--Destroy
	local e1=Effect.CreateEffect(c)
```

### Voidvelg Divine Requiem (`120109037`)

Source: [Rush/Scripts/c120109037.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120109037.lua)

```lua
function cm.initial_effect(c)
	--Summon Procedure
	RD.AddSummonProcedureThree(c,aux.Stringid(m,0))
	--Destroy
	local e1=Effect.CreateEffect(c)
```

### Darkness Transam Crisis (`120253004`)

Source: [Rush/Scripts/c120253004.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120253004.lua)

```lua
function cm.initial_effect(c)
	--Summon Procedure
	RD.AddSummonProcedureThree(c,aux.Stringid(m,2),nil,cm.sumfilter(ATTRIBUTE_LIGHT))
	RD.AddSummonProcedureThree(c,aux.Stringid(m,3),nil,cm.sumfilter(ATTRIBUTE_DARK))
	RD.AddSummonProcedureThree(c,aux.Stringid(m,4),nil,cm.sumfilter(ATTRIBUTE_FIRE))
```
