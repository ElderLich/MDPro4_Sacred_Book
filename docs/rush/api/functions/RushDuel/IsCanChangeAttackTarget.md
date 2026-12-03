# RushDuel.IsCanChangeAttackTarget

Alias: `RD.IsCanChangeAttackTarget`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsCanChangeAttackTarget(card)
```

## Description

Returns true when GetAttackableTarget() contains more than one card, allowing a different attack target to be chosen.

### Upstream source comment

```text
条件: 可以改变攻击对象
```


## Source

[`Rush/Utilities/RDCondition.lua:398`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L398)

```lua
function RushDuel.IsCanChangeAttackTarget(card)
    local g = card:GetAttackableTarget()
    return #g > 1
end
```

## Used By

[Explore 3 Rush card scripts referencing `RushDuel.IsCanChangeAttackTarget`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.IsCanChangeAttackTarget).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Dragon Double-Doom | `120235060` | [Rush/Scripts/c120235060.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120235060.lua) | 1 |
| Burning Wind | `120264061` | [Rush/Scripts/c120264061.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120264061.lua) | 1 |
| Call of the Earthbound | `120120047` | [Rush/Scripts/c120120047.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120120047.lua) | 1 |

## Script Examples

### Dragon Double-Doom (`120235060`)

Source: [Rush/Scripts/c120235060.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120235060.lua)

```lua
end
function cm.target(e,tp,eg,ep,ev,re,r,rp,chk)
	if chk==0 then return RD.IsCanChangeAttackTarget(Duel.GetAttacker()) end
end
function cm.activate(e,tp,eg,ep,ev,re,r,rp)
```

### Burning Wind (`120264061`)

Source: [Rush/Scripts/c120264061.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120264061.lua)

```lua
	RD.SelectAndDoAction(aux.Stringid(m,1),cm.filter,tp,LOCATION_MZONE,0,1,1,nil,function(g)
		RD.AttachAtkDef(e,g:GetFirst(),1000,0,RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END)
		if RD.IsCanChangeAttackTarget(tc) and Duel.SelectYesNo(tp,aux.Stringid(m,2)) then
			RD.ChangeAttackTarget(tc,tp,Duel.GetAttackTarget())
		end
```

### Call of the Earthbound (`120120047`)

Source: [Rush/Scripts/c120120047.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120120047.lua)

```lua
end
function cm.target(e,tp,eg,ep,ev,re,r,rp,chk)
	if chk==0 then return RD.IsCanChangeAttackTarget(Duel.GetAttacker()) end
end
function cm.activate(e,tp,eg,ep,ev,re,r,rp)
```
