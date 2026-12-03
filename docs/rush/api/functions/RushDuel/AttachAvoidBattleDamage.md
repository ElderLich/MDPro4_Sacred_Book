# RushDuel.AttachAvoidBattleDamage

Alias: `RD.AttachAvoidBattleDamage`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AttachAvoidBattleDamage(e, card, desc, reset, forced)
```

## Description

Prevents card's controller from taking battle damage in its battles and returns the registered effect.

### Upstream source comment

```text
赋予: 战斗不会让自己受到伤害
```


## Source

[`Rush/Utilities/RDAttach.lua:99`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L99)

```lua
function RushDuel.AttachAvoidBattleDamage(e, card, desc, reset, forced)
    local e1 =  RushDuel.CreateSingleEffect(e, desc, card, EFFECT_AVOID_BATTLE_DAMAGE, 1, reset, forced)
    return e1
end
```

## Used By

[Explore 1 Rush card script referencing `RushDuel.AttachAvoidBattleDamage`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.AttachAvoidBattleDamage).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Rocket Warrior | `120307023` | [Rush/Scripts/c120307023.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120307023.lua) | 1 |

## Script Examples

### Rocket Warrior (`120307023`)

Source: [Rush/Scripts/c120307023.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120307023.lua)

```lua
		if c:IsFaceup() and c:IsRelateToEffect(e) then
			RD.AttachBattleIndes(e,c,1,aux.Stringid(m,2),RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END)
			RD.AttachAvoidBattleDamage(e,c,aux.Stringid(m,3),RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END)
		end
	end)
```
