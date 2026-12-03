# RushDuel.AttachIndesCount

Alias: `RD.AttachIndesCount`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AttachIndesCount(e, card, count, value, desc, reset, forced)
```

## Description

Registers destruction protection with count uses. The supplied value determines which destruction attempts qualify. Returns the count-limited effect.

### Upstream source comment

```text
赋予: 战斗, 效果破坏抗性 (有次数限制)
```


## Source

[`Rush/Utilities/RDAttach.lua:85`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L85)

```lua
function RushDuel.AttachIndesCount(e, card, count, value, desc, reset, forced)
    local e1 = RushDuel.CreateSingleEffect(e, desc, card, EFFECT_INDESTRUCTABLE_COUNT, value, reset, forced)
    e1:SetCountLimit(count)
    return e1
end
```

## Used By

[Explore 1 Rush card script referencing `RushDuel.AttachIndesCount`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.AttachIndesCount).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Insurrection Dragon | `120155016` | [Rush/Scripts/c120155016.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120155016.lua) | 1 |

## Script Examples

### Insurrection Dragon (`120155016`)

Source: [Rush/Scripts/c120155016.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120155016.lua)

```lua
		local atk=Duel.GetFieldGroupCount(tp,LOCATION_MZONE,LOCATION_MZONE)*700
		RD.AttachAtkDef(e,c,atk,0,RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END)
		RD.AttachIndesCount(e,c,1,cm.indval,aux.Stringid(m,1),RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END)
	end
end
```
