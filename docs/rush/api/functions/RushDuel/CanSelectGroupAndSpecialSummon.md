# RushDuel.CanSelectGroupAndSpecialSummon

Alias: `RD.CanSelectGroupAndSpecialSummon`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CanSelectGroupAndSpecialSummon(desc, filter, check, tp, s_range, o_range, min, max, expect, e, pos, break_effect, target_player)
```

## Description

Offers an optional Special Summon of a subgroup satisfying check. The receiving player's available Monster Zones limit its size. Returns the number Summoned or zero when declined.

### Upstream source comment

```text
可选操作: 选择怪兽特殊召唤 (子卡片组)
```


## Source

[`Rush/Utilities/RDAction.lua:149`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L149)

```lua
function RushDuel.CanSelectGroupAndSpecialSummon(desc, filter, check, tp, s_range, o_range, min, max, expect, e, pos, break_effect, target_player)
    local ct = RushDuel.GetMZoneCount(target_player or tp, max)
    if ct >= min then
        return RushDuel._private_action_can_select_group(desc, HINTMSG_SPSUMMON, filter, check, tp, s_range, o_range, min, ct, expect, false, false, RushDuel._special_summon, e, tp, pos, break_effect,
            target_player)
    end
    return 0
end
```

## Used By

[Explore 3 Rush card scripts referencing `RushDuel.CanSelectGroupAndSpecialSummon`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.CanSelectGroupAndSpecialSummon).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Tama Tama Gachance | `120109053` | [Rush/Scripts/c120109053.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120109053.lua) | 1 |
| Fusion Cancel | `120253066` | [Rush/Scripts/c120253066.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120253066.lua) | 1 |
| Ancient Arrive Dragon | `120203009` | [Rush/Scripts/c120203009.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120203009.lua) | 1 |

## Script Examples

### Tama Tama Gachance (`120109053`)

Source: [Rush/Scripts/c120109053.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120109053.lua)

```lua
function cm.activate(e,tp,eg,ep,ev,re,r,rp)
	if RD.DiscardDeck()~=0 and Duel.GetOperatedGroup():IsExists(cm.exfilter,1,nil) then
		RD.CanSelectGroupAndSpecialSummon(aux.Stringid(m,1),aux.NecroValleyFilter(cm.spfilter),cm.spcheck,tp,LOCATION_GRAVE,0,1,3,nil,e,POS_FACEUP,true)
	end
end
```

### Fusion Cancel (`120253066`)

Source: [Rush/Scripts/c120253066.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120253066.lua)

```lua
			local filter=RD.Filter(cm.spfilter,e,sump,tc)
			local check=RD.Check(cm.check,tc)
			RD.CanSelectGroupAndSpecialSummon(aux.Stringid(m,1),filter,check,sump,LOCATION_GRAVE,0,min,min,nil,e,POS_FACEUP)
		end
	end)
```

### Ancient Arrive Dragon (`120203009`)

Source: [Rush/Scripts/c120203009.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120203009.lua)

```lua
			RD.AttachAtkDef(e,tc,-400,0,RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END)
		end)
		RD.CanSelectGroupAndSpecialSummon(aux.Stringid(m,2),aux.NecroValleyFilter(cm.spfilter),aux.dncheck,tp,LOCATION_GRAVE,0,1,2,nil,e,POS_FACEUP,true)
	end)
end
```
