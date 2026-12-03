# RushDuel.AttachTripleTribute

Alias: `RD.AttachTripleTribute`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AttachTripleTribute(e, card, value, desc1, desc2, reset, forced)
```

## Description

Gives card the triple-Tribute effect and creates the matching Tribute Summon procedure. Both use the supplied reset and are returned in that order.

### Upstream source comment

```text
赋予: 三重解放
```


## Source

[`Rush/Utilities/RDAttach.lua:46`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L46)

```lua
function RushDuel.AttachTripleTribute(e, card, value, desc1, desc2, reset, forced)
    local e1 = RushDuel.CreateSingleEffect(e, desc1, card, EFFECT_TRIPLE_TRIBUTE, value, reset, forced)
    local e2 = RushDuel.CreateTripleTribute(e:GetHandler(), card, desc2, value, forced)
    e2:SetReset(reset)
    return e1, e2
end
```

## Used By

[Explore 1 Rush card script referencing `RushDuel.AttachTripleTribute`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.AttachTripleTribute).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Darkness Doom Giant | `120253035` | [Rush/Scripts/c120253035.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120253035.lua) | 1 |

## Script Examples

### Darkness Doom Giant (`120253035`)

Source: [Rush/Scripts/c120253035.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120253035.lua)

```lua
		if RD.SendToHandAndExists(g,e,tp,REASON_EFFECT) and c:IsFaceup() and c:IsRelateToEffect(e) then
			RD.AttachDoubleTribute(e,c,cm.trival,aux.Stringid(m,1),RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END)
			RD.AttachTripleTribute(e,c,cm.trival,aux.Stringid(m,2),aux.Stringid(m,3),RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END)
		end
	end)
```
