# RushDuel.CanRitualSummonWithMaterial

Alias: `RD.CanRitualSummonWithMaterial`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CanRitualSummonWithMaterial(any desc, any type, Card|Group mat, any spfilter, function mat_move, any e, any tp, int pos, any break_effect) -> Card|nil
```

## Description

Offers an optional Ritual Summon using previously chosen materials. Pass the materials in mat, the movement callback in mat_move and the allowed positions in pos. The helper confirms hidden materials and passes the original mat to the movement callback.

## Parameters

- `desc` `any`: Type and behavior are not yet reviewed; see the source.
- `type` `any`: Type and behavior are not yet reviewed; see the source.
- `mat` `Card|Group`: Previously selected materials.
- `spfilter` `any`: Type and behavior are not yet reviewed; see the source.
- `mat_move` `function`: Called with tp, mat and e.
- `e` `any`: Type and behavior are not yet reviewed; see the source.
- `tp` `any`: Type and behavior are not yet reviewed; see the source.
- `pos` `int`: Allowed summon positions.
- `break_effect` `any`: Type and behavior are not yet reviewed; see the source.

## Returns

- `Card|nil`: Chosen Ritual Monster, or nil when declined or unavailable.

## Source

`Rush/Utilities/RDRitual.lua:442`

```lua
function RushDuel.CanRitualSummonWithMaterial(desc, type, mat, spfilter, mat_move, e, tp, pos, break_effect)
    RushDuel.RitualExtraMaterialFilter = nil
    RushDuel.RitualExtraChecker = RushDuel.RitualCheckLocation(e, false, nil)
    local chkf = tp
    local mg = RushDuel.ToGroup(mat):Filter(RushDuel.RitualMaterialFilter, nil, type, nil, e)
    local sg = Duel.GetMatchingGroup(RushDuel.RitualSpecialSummonFilter, tp, LOCATION_EXTRA, 0, nil, e, tp, pos, type, mg, nil, nil, chkf, spfilter)
    local rc = nil
    ::cancel::
    if #sg > 0 and Duel.SelectYesNo(tp, desc) then
        if break_effect then
            Duel.BreakEffect()
        end
        Duel.Hint(HINT_SELECTMSG, tp, HINTMSG_SPSUMMON)
        rc = sg:SelectUnselect(nil, tp, false, true, 1, 1)
        if not rc then
            goto cancel
        end
        local cg = mg:Filter(RushDuel.ConfirmCardFilter, nil)
        if #cg > 0 then
            Duel.ConfirmCards(1 - tp, cg)
        end
        rc:SetMaterial(mg)
        mat_move(tp, mat, e)
        Duel.BreakEffect()
        Duel.SpecialSummon(rc, SUMMON_TYPE_RITUAL, tp, tp, false, false, pos)
        rc:CompleteProcedure()
    end
    RushDuel.RitualExtraMaterialFilter = nil
    RushDuel.RitualExtraChecker = nil
    RushDuel.MinRitualMaterialCount = nil
    RushDuel.MaxRitualMaterialCount = nil
    return rc
end
```

## Guided Examples

Learn how to use this function in context:

- [Rush Fusion And Ritual: Let The Player Choose](/learn/rush-fusion-ritual-choices)

## Used By

Generated from the local `Rush/Scripts/` folder and `rush_cards.cdb`.

- Detected in **2** indexed script(s).
- Search this function in the [Script Explorer](/tools/script-explorer?format=rush&mode=code&q=RushDuel.CanRitualSummonWithMaterial) with `RushDuel.CanRitualSummonWithMaterial`.

| Card | ID | Script | Detected Calls |
| --- | ---: | --- | ---: |
| Lena's Mushroom Soup | `120310055` | [Rush/Scripts/c120310055.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120310055.lua) | 1 |
| Pastel Finder Vivi | `120310034` | [Rush/Scripts/c120310034.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120310034.lua) | 1 |

## Script Examples

### Lena's Mushroom Soup (`120310055`)

Source: [Rush/Scripts/c120310055.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120310055.lua)

```lua
		RD.AttachAtkDef(e,tc,-700,0,RESET_EVENT+RESETS_STANDARD)
		if tc:IsControler(tp) and tc:IsCode(list[1]) then
			RD.CanRitualSummonWithMaterial(aux.Stringid(m,2),RITUAL_ORIGINAL_LEVEL_GREATER,tc,cm.spfilter,RD.RitualToGrave,e,tp,POS_FACEUP,true)
		end
	end)
```

### Pastel Finder Vivi (`120310034`)

Source: [Rush/Scripts/c120310034.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120310034.lua)

```lua
		RD.AttachLevel(e,c,4,RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END)
		if c:IsLevelAbove(8) then
			RD.CanRitualSummonWithMaterial(aux.Stringid(m,1),RITUAL_ORIGINAL_LEVEL_GREATER,c,cm.spfilter,RD.RitualToGrave,e,tp,POS_FACEUP,true)
		end
	end
```
