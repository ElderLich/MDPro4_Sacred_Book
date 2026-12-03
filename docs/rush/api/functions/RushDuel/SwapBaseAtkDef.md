# RushDuel.SwapBaseAtkDef

Alias: `RD.SwapBaseAtkDef`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SwapBaseAtkDef(e, card, reset, forced)
```

## Description

Swaps card's base ATK and DEF until reset when the Rush DEF-change check allows it.

### Upstream source comment

```text
赋予: 交换原本攻守
```


## Source

[`Rush/Utilities/RDAttach.lua:211`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L211)

```lua
function RushDuel.SwapBaseAtkDef(e, card, reset, forced)
    if RushDuel.IsCanChangeDef(card) then
        RushDuel.CreateSingleEffect(e, nil, card, EFFECT_SWAP_BASE_AD, nil, reset, forced)
    end
end
```

## Used By

[Explore 3 Rush card scripts referencing `RushDuel.SwapBaseAtkDef`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.SwapBaseAtkDef).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Sword &amp; Shield | `120155052` | [Rush/Scripts/c120155052.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120155052.lua) | 2 |
| It's Right Behind You! | `120217084` | [Rush/Scripts/c120217084.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120217084.lua) | 1 |
| Shield &amp; Sword | `120140009` | [Rush/Scripts/c120140009.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120140009.lua) | 1 |

## Script Examples

### Sword & Shield (`120155052`)

Source: [Rush/Scripts/c120155052.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120155052.lua)

```lua
	if tc:IsRelateToBattle() and tc:IsFaceup() and RD.IsCanChangeDef(tc)
		and bc:IsRelateToBattle() and bc:IsFaceup() and RD.IsCanChangeDef(bc) then
		RD.SwapBaseAtkDef(e,tc,RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END)
		RD.SwapBaseAtkDef(e,bc,RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END)
		RD.CanSelectAndDoAction(aux.Stringid(m,1),HINTMSG_ATOHAND,aux.NecroValleyFilter(cm.thfilter),tp,LOCATION_GRAVE,0,1,1,nil,function(g)
```

### It's Right Behind You! (`120217084`)

Source: [Rush/Scripts/c120217084.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120217084.lua)

```lua
	if RD.SelectAndSpecialSummon(aux.NecroValleyFilter(cm.spfilter),tp,LOCATION_HAND+LOCATION_GRAVE,0,1,1,nil,e,POS_FACEUP)~=0 then
		local tc=Duel.GetOperatedGroup():GetFirst()
		RD.SwapBaseAtkDef(e,tc,RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END)
	end
end
```

### Shield & Sword (`120140009`)

Source: [Rush/Scripts/c120140009.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120140009.lua)

```lua
	local g=Duel.GetMatchingGroup(cm.filter,tp,LOCATION_MZONE,LOCATION_MZONE,nil)
	g:ForEach(function(tc)
		RD.SwapBaseAtkDef(e,tc,RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END)
	end)
end
```
