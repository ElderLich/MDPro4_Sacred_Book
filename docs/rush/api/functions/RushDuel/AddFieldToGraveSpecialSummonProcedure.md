# RushDuel.AddFieldToGraveSpecialSummonProcedure

Alias: `RD.AddFieldToGraveSpecialSummonProcedure`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AddFieldToGraveSpecialSummonProcedure(card, desc, filter, location, count, value, position)
```

## Description

Registers and returns a Special Summon procedure from the hand that sends exactly count matching cards from your specified location to the GY. The selection must leave room for the incoming monster.

### Upstream source comment

```text
添加手卡特殊召唤手续: 把场上的卡送去墓地
```


## Source

[`Rush/Utilities/RDSummon.lua:485`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L485)

```lua
function RushDuel.AddFieldToGraveSpecialSummonProcedure(card, desc, filter, location, count, value, position)
    local con = RushDuel.FieldToGraveSpecialSummonCondition(filter, count, location)
    local tg = RushDuel.FieldToGraveSpecialSummonTarget(filter, count, location)
    local op = RushDuel.FieldToGraveSpecialSummonOperation
    local e1 = RD.AddHandSpecialSummonProcedure(card, desc, con, tg, op, value, position)
    return e1
end
```

## Used By

[Explore 6 Rush card scripts referencing `RushDuel.AddFieldToGraveSpecialSummonProcedure`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.AddFieldToGraveSpecialSummonProcedure).

::: details Browse 6 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Card 120313021 | `120313021` | [Rush/Scripts/c120313021.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120313021.lua) | 1 |
| Player #C39: Home Run Smasher V | `120305028` | [Rush/Scripts/c120305028.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120305028.lua) | 1 |
| Brassdes of the Wicked Wheels | `120304033` | [Rush/Scripts/c120304033.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120304033.lua) | 1 |
| The Black Witch Facing the Temple | `120309048` | [Rush/Scripts/c120309048.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120309048.lua) | 1 |
| The Flame Dragon Haunting the Temple | `120309047` | [Rush/Scripts/c120309047.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120309047.lua) | 1 |
| Great Moth | `120298035` | [Rush/Scripts/c120298035.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120298035.lua) | 1 |

:::

## Script Examples

### Card 120313021 (`120313021`)

Source: [Rush/Scripts/c120313021.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120313021.lua)

```lua
	RD.AddCodeList(c,list)
	--Special Summon Procedure
	RD.AddFieldToGraveSpecialSummonProcedure(c,aux.Stringid(m,0),cm.spconfilter,LOCATION_MZONE,1)
	--Special Summon
	local e1=Effect.CreateEffect(c)
```

### Player #C39: Home Run Smasher V (`120305028`)

Source: [Rush/Scripts/c120305028.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120305028.lua)

```lua
function cm.initial_effect(c)
	--Special Summon Procedure
	RD.AddFieldToGraveSpecialSummonProcedure(c,aux.Stringid(m,0),cm.spconfilter,LOCATION_MZONE,1)
	--Destroy
	local e1=Effect.CreateEffect(c)
```

### Brassdes of the Wicked Wheels (`120304033`)

Source: [Rush/Scripts/c120304033.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120304033.lua)

```lua
	RD.AddCodeList(c,list)
	--Special Summon Procedure
	RD.AddFieldToGraveSpecialSummonProcedure(c,aux.Stringid(m,0),cm.spconfilter,LOCATION_MZONE,1)
	--Atk Up
	local e1=Effect.CreateEffect(c)
```
