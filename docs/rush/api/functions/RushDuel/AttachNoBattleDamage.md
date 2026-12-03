# RushDuel.AttachNoBattleDamage

Alias: `RD.AttachNoBattleDamage`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AttachNoBattleDamage(e, card, desc, reset, forced)
```

## Description

Prevents battle damage to both players in card's battles. Returns the effect protecting its controller and the effect preventing it from inflicting battle damage.

### Upstream source comment

```text
赋予: 战斗不会让双方受到伤害
```


## Source

[`Rush/Utilities/RDAttach.lua:104`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L104)

```lua
function RushDuel.AttachNoBattleDamage(e, card, desc, reset, forced)
    local e1 =  RushDuel.CreateSingleEffect(e, desc, card, EFFECT_AVOID_BATTLE_DAMAGE, 1, reset, forced)
    local e2 =  RushDuel.CreateSingleEffect(e, desc, card, EFFECT_NO_BATTLE_DAMAGE, 1, reset, forced)
    return e1, e2
end
```

## Used By

[Explore 2 Rush card scripts referencing `RushDuel.AttachNoBattleDamage`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.AttachNoBattleDamage).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Brassdes of the Diabolic Duds | `120301073` | [Rush/Scripts/c120301073.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120301073.lua) | 1 |
| The Disciple of Sacred Silence | `120306066` | [Rush/Scripts/c120306066.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120306066.lua) | 1 |

## Script Examples

### Brassdes of the Diabolic Duds (`120301073`)

Source: [Rush/Scripts/c120301073.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120301073.lua)

```lua
			local tc=g:GetFirst()
			RD.AttachAtkDef(e,c,tc:GetAttack(),0,RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END)
			RD.AttachNoBattleDamage(e,c,aux.Stringid(m,2),RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END+RESET_OPPO_TURN)
		end)
	end
```

### The Disciple of Sacred Silence (`120306066`)

Source: [Rush/Scripts/c120306066.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120306066.lua)

```lua
	local c=e:GetHandler()
	if c:IsFaceup() and c:IsRelateToEffect(e) then
		RD.AttachNoBattleDamage(e,c,aux.Stringid(m,1),RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END+RESET_OPPO_TURN)
		RD.CanSelectAndDoAction(aux.Stringid(m,1),HINTMSG_ATOHAND,aux.NecroValleyFilter(cm.thfilter),tp,LOCATION_GRAVE,0,1,1,nil,function(sg)
			RD.SendToHandAndExists(sg,e,tp,REASON_EFFECT)
```
