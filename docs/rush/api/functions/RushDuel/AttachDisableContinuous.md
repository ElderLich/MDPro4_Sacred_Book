# RushDuel.AttachDisableContinuous

Alias: `RD.AttachDisableContinuous`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AttachDisableContinuous(e, card, desc, reset, forced)
```

## Description

Registers and returns EFFECT_DISABLE on card to negate its continuous effects until reset.

### Upstream source comment

```text
赋予: 永续效果无效化
```


## Source

[`Rush/Utilities/RDAttach.lua:198`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L198)

```lua
function RushDuel.AttachDisableContinuous(e, card, desc, reset, forced)
    return RushDuel.CreateSingleEffect(e, desc, card, EFFECT_DISABLE, nil, reset, forced)
end
```

## Used By

[Explore 1 Rush card script referencing `RushDuel.AttachDisableContinuous`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.AttachDisableContinuous).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Darkness Galactica Oblivion | `120253036` | [Rush/Scripts/c120253036.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120253036.lua) | 1 |

## Script Examples

### Darkness Galactica Oblivion (`120253036`)

Source: [Rush/Scripts/c120253036.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120253036.lua)

```lua
		RD.AttachAtkDef(e,tc,-atk,0,RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END)
		if RD.IsCanAttachDisableContinuous(tc) and Duel.SelectYesNo(tp,aux.Stringid(m,2)) then
			RD.AttachDisableContinuous(e,tc,aux.Stringid(m,3),RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END)
		end
	end)
```
