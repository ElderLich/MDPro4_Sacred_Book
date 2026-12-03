# RushDuel.FusionToDeckBottom

Alias: `RD.FusionToDeckBottom`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.FusionToDeckBottom(tp, mat)
```

## Description

Reveals hand and face-down Monster Zone materials, then calls the Deck-bottom placement helper with the effect, material and Fusion reasons.

### Upstream source comment

```text
素材去向: 卡组下面
```


## Source

[`Rush/Utilities/RDFusion.lua:636`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L636)

```lua
function RushDuel.FusionToDeckBottom(tp, mat)
    local g = mat:Filter(RushDuel.FusionConfirmFilter, nil)
    if #g > 0 then
        Duel.ConfirmCards(1 - tp, g)
    end
    Auxiliary.PlaceCardsOnDeckBottom(tp, mat, REASON_EFFECT + REASON_MATERIAL + REASON_FUSION)
end
```

## Used By

[Explore 5 Rush card scripts referencing `RushDuel.FusionToDeckBottom`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.FusionToDeckBottom).

::: details Browse 5 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Slay the Star Protector's Gunslinger | `120306010` | [Rush/Scripts/c120306010.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120306010.lua) | 1 |
| Y-Trial Dragon | `120305009` | [Rush/Scripts/c120305009.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120305009.lua) | 1 |
| Z-Trial Tank | `120305010` | [Rush/Scripts/c120305010.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120305010.lua) | 1 |
| Dark Calling | `120311025` | [Rush/Scripts/c120311025.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120311025.lua) | 1 |
| Miracle Fusion | `120263031` | [Rush/Scripts/c120263031.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120263031.lua) | 1 |

:::

## Script Examples

### Slay the Star Protector's Gunslinger (`120306010`)

Source: [Rush/Scripts/c120306010.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120306010.lua)

```lua
	if RD.SendDeckTopToGraveAndExists(tp,1,cm.filter,1,nil)
		and c:IsFaceup() and c:IsRelateToEffect(e) then
		RD.CanFusionSummon(aux.Stringid(m,1),cm.matfilter,cm.spfilter,cm.exfilter,LOCATION_GRAVE,0,nil,RD.FusionToDeckBottom,e,tp,POS_FACEUP,true,true)
	end
end
```

### Y-Trial Dragon (`120305009`)

Source: [Rush/Scripts/c120305009.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120305009.lua)

```lua
	if c:IsFaceup() and c:IsRelateToEffect(e) then
		RD.ChangeCode(e,c,list[1],RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END)
		RD.CanFusionSummon(aux.Stringid(m,1),cm.matfilter,cm.spfilter,cm.exfilter,LOCATION_GRAVE,0,nil,RD.FusionToDeckBottom,e,tp,POS_FACEUP,true,true)
	end
end
```

### Z-Trial Tank (`120305010`)

Source: [Rush/Scripts/c120305010.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120305010.lua)

```lua
	if c:IsFaceup() and c:IsRelateToEffect(e) then
		RD.ChangeCode(e,c,list[1],RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END)
		RD.CanFusionSummon(aux.Stringid(m,1),cm.matfilter,cm.spfilter,cm.exfilter,LOCATION_GRAVE,0,nil,RD.FusionToDeckBottom,e,tp,POS_FACEUP,true,true)
	end
end
```
