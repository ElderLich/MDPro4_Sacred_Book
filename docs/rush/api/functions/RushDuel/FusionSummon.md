# RushDuel.FusionSummon

Alias: `RD.FusionSummon`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.FusionSummon(matfilter, spfilter, exfilter, s_range, o_range, mat_check, mat_move, e, tp, pos, break_effect, including_self, self_leave)
```

## Description

Performs a Fusion Summon when the specified filters and material sources allow one, optionally breaking the effect first. Returns the selected Fusion Monster, or nil if there is no legal choice.

### Upstream source comment

```text
强制进行融合召唤
```


## Source

[`Rush/Utilities/RDFusion.lua:570`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L570)

```lua
function RushDuel.FusionSummon(matfilter, spfilter, exfilter, s_range, o_range, mat_check, mat_move, e, tp, pos, break_effect, including_self, self_leave)
    local include = including_self or false
    local leave = self_leave or false
    RushDuel.FusionExtraChecker = RushDuel.FusionCheckLocation(e, self_leave, mat_check)
    local fusionable, list, chkf, gc = RushDuel.GetFusionSummonData(e, tp, pos, matfilter, spfilter, exfilter, s_range, o_range, include, leave, nil, e)
    local fc = nil
    if fusionable then
        if break_effect then
            Duel.BreakEffect()
        end
        fc = RushDuel.ExecuteFusionSummon(e, tp, pos, list, chkf, gc, mat_move)
    end
    RushDuel.FusionExtraChecker = nil
    return fc
end
```

## Used By

[Explore 1 Rush card script referencing `RushDuel.FusionSummon`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.FusionSummon).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Dice Key Mix | `120272007` | [Rush/Scripts/c120272007.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120272007.lua) | 1 |

## Script Examples

### Dice Key Mix (`120272007`)

Source: [Rush/Scripts/c120272007.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120272007.lua)

```lua
		end)
	elseif d>=2 and d<=6 then
		local fc=RD.FusionSummon(cm.matfilter,nil,nil,0,0,nil,RD.FusionToGrave,e,tp,POS_FACEUP)
		if fc and fc:IsFaceup() and d==5 or d==6 then
			RD.AttachEffectIndes(e,fc,cm.indval,aux.Stringid(m,1),RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END)
```
