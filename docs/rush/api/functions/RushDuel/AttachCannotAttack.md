# RushDuel.AttachCannotAttack

Alias: `RD.AttachCannotAttack`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AttachCannotAttack(e, card, desc, reset, forced)
```

## Description

Registers and returns an effect preventing card from attacking until reset.

### Upstream source comment

```text
赋予: 不能攻击
```


## Source

[`Rush/Utilities/RDAttach.lua:170`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L170)

```lua
function RushDuel.AttachCannotAttack(e, card, desc, reset, forced)
    return RushDuel.CreateSingleEffect(e, desc, card, EFFECT_CANNOT_ATTACK, nil, reset, forced)
end
```

## Used By

[Explore 10 Rush card scripts referencing `RushDuel.AttachCannotAttack`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.AttachCannotAttack).

::: details Browse 10 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Invitation to a Delirious Dream](/examples/rush-cards/120261066) | `120261066` | [Rush/Scripts/c120261066.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120261066.lua) | 1 |
| Instant Fusion | `120305053` | [Rush/Scripts/c120305053.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120305053.lua) | 1 |
| The Swordsman Who Doles Out Victory | `120290023` | [Rush/Scripts/c120290023.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120290023.lua) | 1 |
| Summoner Monk | `120307009` | [Rush/Scripts/c120307009.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120307009.lua) | 1 |
| Harpie Lady 3 | `120247006` | [Rush/Scripts/c120247006.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120247006.lua) | 1 |
| Card 120109070 | `120109070` | [Rush/Scripts/c120109070.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120109070.lua) | 1 |
| Tribute Doll | `120214009` | [Rush/Scripts/c120214009.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120214009.lua) | 1 |
| Super Conductor Tyranno | `120274078` | [Rush/Scripts/c120274078.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120274078.lua) | 1 |
| Mind Control | `120280029` | [Rush/Scripts/c120280029.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120280029.lua) | 1 |
| Silent Doom | `120234004` | [Rush/Scripts/c120234004.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120234004.lua) | 1 |

:::

## Script Examples

### Invitation to a Delirious Dream (`120261066`)

Source: [Rush/Scripts/c120261066.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120261066.lua)

```lua
		local tc=g:GetFirst()
		if Duel.GetControl(tc,tp)~=0 then
			RD.AttachCannotAttack(e,tc,aux.Stringid(m,1),RESET_EVENT+RESETS_STANDARD)
			RD.AttachCannotTrigger(e,tc,aux.Stringid(m,2),RESET_EVENT+RESETS_STANDARD)
		end
```

### Instant Fusion (`120305053`)

Source: [Rush/Scripts/c120305053.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120305053.lua)

```lua
		tc:SetMaterial(nil)
		if Duel.SpecialSummon(tc,SUMMON_TYPE_FUSION,tp,tp,false,false,POS_FACEUP)~=0 then
			RD.AttachCannotAttack(e,tc,aux.Stringid(m,1),RESET_EVENT+RESETS_STANDARD)
			RD.AttachEndPhase(e,tc,tp,m,cm.tgop,aux.Stringid(m,2),true)
		end
```

### The Swordsman Who Doles Out Victory (`120290023`)

Source: [Rush/Scripts/c120290023.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120290023.lua)

```lua
			RD.SendToHandAndExists(g,e,tp,REASON_EFFECT)
		end)
		RD.AttachCannotAttack(e,c,aux.Stringid(m,2),RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END)
	end
end
```
