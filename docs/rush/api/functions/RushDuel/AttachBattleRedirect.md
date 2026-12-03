# RushDuel.AttachBattleRedirect

Alias: `RD.AttachBattleRedirect`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AttachBattleRedirect(e, card, value, desc, reset, forced)
```

## Description

Registers and returns a redirection effect for monsters card destroys in battle. Supply the destination as value.

### Upstream source comment

```text
赋予: 战破重定向
```


## Source

[`Rush/Utilities/RDAttach.lua:38`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L38)

```lua
function RushDuel.AttachBattleRedirect(e, card, value, desc, reset, forced)
    return RushDuel.CreateSingleEffect(e, desc, card, EFFECT_BATTLE_DESTROY_REDIRECT, value, reset, forced)
end
```

## Used By

[Explore 1 Rush card script referencing `RushDuel.AttachBattleRedirect`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.AttachBattleRedirect).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Dark Magician of Chaos | `120307001` | [Rush/Scripts/c120307001.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120307001.lua) | 1 |

## Script Examples

### Dark Magician of Chaos (`120307001`)

Source: [Rush/Scripts/c120307001.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120307001.lua)

```lua
	local c=e:GetHandler()
	if c:IsFaceup() and c:IsRelateToEffect(e) then
		RD.AttachBattleRedirect(e,c,LOCATION_DECKBOT,aux.Stringid(m,1),RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END)
	end
	RD.CreateCannotActivateSameCodeEffect(e,aux.Stringid(m,2),m,tp,list[1])
```
