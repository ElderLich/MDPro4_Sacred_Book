# RushDuel.AttachCannotBeRitualMaterial

Alias: `RD.AttachCannotBeRitualMaterial`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AttachCannotBeRitualMaterial(e, card, value, desc, reset, forced)
```

## Description

Adds the Rush Ritual Material restriction checked by the Ritual helpers. Returns the registered effect with the supplied value and reset.

### Upstream source comment

```text
赋予: 不能作为仪式术召唤的素材
```


## Source

[`Rush/Utilities/RDAttach.lua:190`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L190)

```lua
function RushDuel.AttachCannotBeRitualMaterial(e, card, value, desc, reset, forced)
    return RushDuel.CreateSingleEffect(e, desc, card, EFFECT_CANNOT_BE_RITUAL_MATERIAL, value, reset, forced)
end
```

## Used By

[Explore 1 Rush card script referencing `RushDuel.AttachCannotBeRitualMaterial`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.AttachCannotBeRitualMaterial).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Necromaid Trickment](/examples/rush-cards/120294063) | `120294063` | [Rush/Scripts/c120294063.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120294063.lua) | 1 |

## Script Examples

### Necromaid Trickment (`120294063`)

Source: [Rush/Scripts/c120294063.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120294063.lua)

```lua
			local e1=RD.AttachCannotTribute(e,tc,cm.sumlimit,aux.Stringid(m,1),RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END)
			e1:SetLabel(tp)
			local e2=RD.AttachCannotBeRitualMaterial(e,tc,cm.ritlimit,aux.Stringid(m,2),RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END)
			e2:SetLabel(tp)
		end)
```
