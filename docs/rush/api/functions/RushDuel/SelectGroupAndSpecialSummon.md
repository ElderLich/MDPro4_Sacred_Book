# RushDuel.SelectGroupAndSpecialSummon

Alias: `RD.SelectGroupAndSpecialSummon`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SelectGroupAndSpecialSummon(filter, check, tp, s_range, o_range, min, max, expect, e, pos, break_effect, target_player)
```

## Description

Special Summons a selected subgroup satisfying check in the supplied position. Caps the selection at the receiving player's available Monster Zones and returns the number Summoned.

### Upstream source comment

```text
操作: 选择怪兽特殊召唤 (子卡片组)
```


## Source

[`Rush/Utilities/RDAction.lua:140`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L140)

```lua
function RushDuel.SelectGroupAndSpecialSummon(filter, check, tp, s_range, o_range, min, max, expect, e, pos, break_effect, target_player)
    local ct = RushDuel.GetMZoneCount(target_player or tp, max)
    if ct >= min then
        return RushDuel._private_action_select_group(HINTMSG_SPSUMMON, filter, check, tp, s_range, o_range, min, ct, expect, false, false, RushDuel._special_summon, e, tp, pos, break_effect,
            target_player)
    end
    return 0
end
```

## Used By

[Explore 9 Rush card scripts referencing `RushDuel.SelectGroupAndSpecialSummon`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.SelectGroupAndSpecialSummon).

::: details Browse 9 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Rescue Rabbit](/examples/rush-cards/120109057) | `120109057` | [Rush/Scripts/c120109057.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120109057.lua) | 1 |
| Star Cat Destronya | `120235037` | [Rush/Scripts/c120235037.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120235037.lua) | 1 |
| Finalize Phoenix | `120231046` | [Rush/Scripts/c120231046.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120231046.lua) | 1 |
| The Dragiastar | `120235035` | [Rush/Scripts/c120235035.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120235035.lua) | 1 |
| Evil Star Beacon | `120155041` | [Rush/Scripts/c120155041.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120155041.lua) | 1 |
| Valkyrion the Unity Warrior | `120260025` | [Rush/Scripts/c120260025.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120260025.lua) | 1 |
| Hero Descent | `120264056` | [Rush/Scripts/c120264056.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120264056.lua) | 1 |
| Major Audition | `120246071` | [Rush/Scripts/c120246071.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120246071.lua) | 1 |
| Stone of the Dark Magicians | `120246083` | [Rush/Scripts/c120246083.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120246083.lua) | 1 |

:::

## Script Examples

### Rescue Rabbit (`120109057`)

Source: [Rush/Scripts/c120109057.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120109057.lua)

```lua
end
function cm.operation(e,tp,eg,ep,ev,re,r,rp)
	if RD.SelectGroupAndSpecialSummon(aux.NecroValleyFilter(cm.spfilter),cm.check,tp,LOCATION_GRAVE,0,2,2,nil,e,POS_FACEUP)~=0 then
		local g=Duel.GetOperatedGroup()
		g:ForEach(function(tc)
```

### Star Cat Destronya (`120235037`)

Source: [Rush/Scripts/c120235037.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120235037.lua)

```lua
end
function cm.operation(e,tp,eg,ep,ev,re,r,rp)
	if RD.SelectGroupAndSpecialSummon(aux.NecroValleyFilter(cm.spfilter),cm.check,tp,LOCATION_GRAVE,0,2,2,nil,e,POS_FACEUP)~=0 then
		local og=Duel.GetOperatedGroup():Filter(cm.exfilter,nil)
		og:ForEach(function(tc)
```

### Finalize Phoenix (`120231046`)

Source: [Rush/Scripts/c120231046.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120231046.lua)

```lua
	local lv=g:GetSum(Card.GetLevel,nil)
	local check=RD.Check(cm.check,lv,tp)
	RD.SelectGroupAndSpecialSummon(aux.NecroValleyFilter(cm.spfilter),check,tp,LOCATION_GRAVE,0,1,2,nil,e,POS_FACEUP)
end
```
