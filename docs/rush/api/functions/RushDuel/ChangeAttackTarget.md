# RushDuel.ChangeAttackTarget

Alias: `RD.ChangeAttackTarget`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.ChangeAttackTarget(card, player, target)
```

## Description

Lets player select a monster from card's attackable targets. Returns true for the original target, the result of changing to a different target, or nil if no card is selected.

### Upstream source comment

```text
操作: 改变攻击对象
```


## Source

[`Rush/Utilities/RDAction.lua:552`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L552)

```lua
function RushDuel.ChangeAttackTarget(card, player, target)
    local g = card:GetAttackableTarget()
    Duel.Hint(HINT_SELECTMSG, player, HINTMSG_ATTACKTARGET)
    local sg = g:Select(player, 1, 1, nil)
    local tc = sg:GetFirst()
    return tc and (tc == target or Duel.ChangeAttackTarget(tc))
end
```

## Used By

[Explore 3 Rush card scripts referencing `RushDuel.ChangeAttackTarget`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.ChangeAttackTarget).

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
function cm.activate(e,tp,eg,ep,ev,re,r,rp)
	if RD.ChangeAttackTarget(Duel.GetAttacker(),tp,Duel.GetAttackTarget()) then
		local mg=Duel.GetMatchingGroup(Card.IsFaceup,tp,LOCATION_MZONE,0,nil)
		if mg:CheckSubGroup(cm.check,2,2) then
```

### Burning Wind (`120264061`)

Source: [Rush/Scripts/c120264061.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120264061.lua)

```lua
		RD.AttachAtkDef(e,g:GetFirst(),1000,0,RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END)
		if RD.IsCanChangeAttackTarget(tc) and Duel.SelectYesNo(tp,aux.Stringid(m,2)) then
			RD.ChangeAttackTarget(tc,tp,Duel.GetAttackTarget())
		end
	end)
```

### Call of the Earthbound (`120120047`)

Source: [Rush/Scripts/c120120047.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120120047.lua)

```lua
end
function cm.activate(e,tp,eg,ep,ev,re,r,rp)
	RD.ChangeAttackTarget(Duel.GetAttacker(),tp,Duel.GetAttackTarget())
end
```
