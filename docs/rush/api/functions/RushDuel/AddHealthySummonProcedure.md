# RushDuel.AddHealthySummonProcedure

Alias: `RD.AddHealthySummonProcedure`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AddHealthySummonProcedure(card, desc, attack)
```

## Description

Registers and returns a no-Tribute Normal Summon procedure for a Level 5 or higher monster. Summoning this way sets its base ATK to attack in the Monster Zone.

### Upstream source comment

```text
添加不用解放的妥协召唤手续 (改变原本攻击力)
```


## Source

[`Rush/Utilities/RDSummon.lua:170`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L170)

```lua
function RushDuel.AddHealthySummonProcedure(card, desc, attack)
    return RushDuel.AddSummonProcedureZero(card, desc, nil, RushDuel.SummonAttackChangeOperation(attack))
end
```

## Used By

[Explore 6 Rush card scripts referencing `RushDuel.AddHealthySummonProcedure`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.AddHealthySummonProcedure).

::: details Browse 6 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Healthie Shanlong | `120306020` | [Rush/Scripts/c120306020.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120306020.lua) | 1 |
| Healthie Sati | `120306024` | [Rush/Scripts/c120306024.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120306024.lua) | 1 |
| Beast King Barbaros | `120300000` | [Rush/Scripts/c120300000.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120300000.lua) | 1 |
| Healthie Rem | `120306022` | [Rush/Scripts/c120306022.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120306022.lua) | 1 |
| Healthie Cafferin | `120306019` | [Rush/Scripts/c120306019.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120306019.lua) | 1 |
| Healthie Lamilla | `120306021` | [Rush/Scripts/c120306021.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120306021.lua) | 1 |

:::

## Script Examples

### Healthie Shanlong (`120306020`)

Source: [Rush/Scripts/c120306020.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120306020.lua)

```lua
	RD.AddCodeList(c,list)
	--Summon Procedure
	RD.AddHealthySummonProcedure(c,aux.Stringid(m,0),1000)
	--To Grave
	local e1=Effect.CreateEffect(c)
```

### Healthie Sati (`120306024`)

Source: [Rush/Scripts/c120306024.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120306024.lua)

```lua
function cm.initial_effect(c)
	--Summon Procedure
	RD.AddHealthySummonProcedure(c,aux.Stringid(m,0),1000)
	--Special Summon
	local e1=Effect.CreateEffect(c)
```

### Beast King Barbaros (`120300000`)

Source: [Rush/Scripts/c120300000.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120300000.lua)

```lua
function cm.initial_effect(c)
	--Summon Procedure
	RD.AddHealthySummonProcedure(c,aux.Stringid(m,0),1900)
	RD.AddSummonProcedureThree(c,aux.Stringid(m,1),nil,cm.sumfilter)
	--Destroy
```
