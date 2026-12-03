# RushDuel.IsCanAttachDisableContinuous

Alias: `RD.IsCanAttachDisableContinuous`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsCanAttachDisableContinuous(card)
```

## Description

Requires a recorded continuous effect on the card or its Maximum pieces and the absence of EFFECT_DISABLE on the card. A card without a recorded effect can yield nil.

### Upstream source comment

```text
条件: 可否赋予效果 - 永续效果无效化
```


## Source

[`Rush/Utilities/RDCondition.lua:350`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L350)

```lua
function RushDuel.IsCanAttachDisableContinuous(card)
    return RushDuel.IsHasContinuousEffect(card) and not card:IsHasEffect(EFFECT_DISABLE)
end
```

## Used By

[Explore 1 Rush card script referencing `RushDuel.IsCanAttachDisableContinuous`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.IsCanAttachDisableContinuous).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Darkness Galactica Oblivion | `120253036` | [Rush/Scripts/c120253036.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120253036.lua) | 1 |

## Script Examples

### Darkness Galactica Oblivion (`120253036`)

Source: [Rush/Scripts/c120253036.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120253036.lua)

```lua
		local atk=tc:GetBaseAttack()
		RD.AttachAtkDef(e,tc,-atk,0,RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END)
		if RD.IsCanAttachDisableContinuous(tc) and Duel.SelectYesNo(tp,aux.Stringid(m,2)) then
			RD.AttachDisableContinuous(e,tc,aux.Stringid(m,3),RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END)
		end
```
