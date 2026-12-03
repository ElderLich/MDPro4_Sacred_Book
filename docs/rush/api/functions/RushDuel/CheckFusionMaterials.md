# RushDuel.CheckFusionMaterials

Alias: `RD.CheckFusionMaterials`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CheckFusionMaterials(group, fc, sub, funcs)
```

## Description

Returns whether distinct cards from group can fill all material predicates in funcs for fc. Passing sub allows one material to qualify as a substitute.

### Upstream source comment

```text
检查融合素材 (多组素材使用)
```


## Source

[`Rush/Utilities/RDFunction.lua:227`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFunction.lua#L227)

```lua
function RushDuel.CheckFusionMaterials(group, fc, sub, funcs)
    if #group < #funcs then
        return false
    end
    local sg = Group.CreateGroup()
    return group:IsExists(RushDuel.CheckFusionMaterialsStep, 1, nil, group, sg, fc, sub, table.unpack(funcs))
end
```

## Used By

[Explore 2 Rush card scripts referencing `RushDuel.CheckFusionMaterials`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.CheckFusionMaterials).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [YXZ-Cannon Dragon](/examples/rush-cards/120305004) | `120305004` | [Rush/Scripts/c120305004.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120305004.lua) | 4 |
| XYZ-Dragon Cannon | `120305003` | [Rush/Scripts/c120305003.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120305003.lua) | 4 |

## Script Examples

### YXZ-Cannon Dragon (`120305004`)

Source: [Rush/Scripts/c120305004.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120305004.lua)

```lua
function cm.check(g,tp,fc,chkf)
	if g:GetCount()==3 then
		return RD.CheckFusionMaterials(g,fc,true,{cm.matfilter1,cm.matfilter2,cm.matfilter3})
	else
		return RD.CheckFusionMaterials(g,fc,true,{cm.matfilter1,cm.matfilter23})
```

### XYZ-Dragon Cannon (`120305003`)

Source: [Rush/Scripts/c120305003.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120305003.lua)

```lua
function cm.check(g,tp,fc,chkf)
	if g:GetCount()==3 then
		return RD.CheckFusionMaterials(g,fc,true,{cm.matfilter1,cm.matfilter2,cm.matfilter3})
	else
		return RD.CheckFusionMaterials(g,fc,true,{cm.matfilter1,cm.matfilter23})
```
