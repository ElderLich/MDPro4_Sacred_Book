# RushDuel.CanSelectAndToHandOrSpecialSummon

Alias: `RD.CanSelectAndToHandOrSpecialSummon`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CanSelectAndToHandOrSpecialSummon(desc, hint, filter, tp, s_range, o_range, expect, e, pos, break_effect, target_player)
```

## Description

Offers tp the choice to take one matching card, then to add it to hand or Special Summon it as available. Returns the move's success as a boolean or numeric zero when no card is selected.

### Upstream source comment

```text
可选操作: 选择怪兽加入手卡或者特殊召唤 (限定 1 只怪兽)
```


## Source

[`Rush/Utilities/RDAction.lua:173`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L173)

```lua
function RushDuel.CanSelectAndToHandOrSpecialSummon(desc, hint, filter, tp, s_range, o_range, expect, e, pos, break_effect, target_player)
    return RushDuel._private_action_can_select_match(desc, hint, filter, tp, s_range, o_range, 1, 1, expect, false, false, function(g)
        local tc = g:GetFirst()
        local ft = RushDuel.GetMZoneCount(target_player or tp, 1)
        if tc:IsAbleToHand() and (not RD.IsCanBeSpecialSummoned(tc, e, tp, pos) or ft <= 0 or Duel.SelectOption(tp, 1190, 1152) == 0) then
            if break_effect then
                Duel.BreakEffect()
            end
            return RushDuel.SendToHandAndExists(tc, e, tp, REASON_EFFECT)
        else
            return RushDuel._special_summon(tc, e, tp, pos, break_effect, target_player)~=0
        end
    end, e, tp)
end
```

## Used By

[Explore 2 Rush card scripts referencing `RushDuel.CanSelectAndToHandOrSpecialSummon`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.CanSelectAndToHandOrSpecialSummon).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Hydro Blaster Mini Bluefin | `120253017` | [Rush/Scripts/c120253017.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120253017.lua) | 1 |
| Geefor the Defiant Soul | `120298006` | [Rush/Scripts/c120298006.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120298006.lua) | 1 |

## Script Examples

### Hydro Blaster Mini Bluefin (`120253017`)

Source: [Rush/Scripts/c120253017.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120253017.lua)

```lua
		local atk=g:GetSum(Card.GetLevel)*100
		RD.AttachAtkDef(e,c,atk,0,RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END)
		RD.CanSelectAndToHandOrSpecialSummon(aux.Stringid(m,1),aux.Stringid(m,2),aux.NecroValleyFilter(cm.exfilter),tp,LOCATION_GRAVE,0,nil,e,POS_FACEUP,true)
	end
end
```

### Geefor the Defiant Soul (`120298006`)

Source: [Rush/Scripts/c120298006.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120298006.lua)

```lua
	if c:IsFaceup() and c:IsRelateToEffect(e) then
		RD.AttachLevel(e,c,1,RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END)
		RD.CanSelectAndToHandOrSpecialSummon(aux.Stringid(m,1),aux.Stringid(m,2),aux.NecroValleyFilter(cm.exfilter),tp,LOCATION_GRAVE,0,nil,e,POS_FACEUP,true)
	end
end
```
