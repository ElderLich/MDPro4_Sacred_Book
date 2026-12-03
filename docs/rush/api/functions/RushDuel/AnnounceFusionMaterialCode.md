# RushDuel.AnnounceFusionMaterialCode

Alias: `RD.AnnounceFusionMaterialCode`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AnnounceFusionMaterialCode(player, card, target)
```

## Description

Lets player announce one named material listed on target whose code differs from card's names. Returns the chosen code, or nil if no such code exists.

### Upstream source comment

```text
宣言融合素材的卡名
```


## Source

[`Rush/Utilities/RDFusion.lua:657`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFusion.lua#L657)

```lua
function RushDuel.AnnounceFusionMaterialCode(player, card, target)
    local codes = RushDuel.GetAnnouncableFusionMaterialCodes(card, target)
    if #codes > 0 then
        return RushDuel.AnnounceCodes(player, codes)
    else
        return nil
    end
end
```

## Used By

[Explore 6 Rush card scripts referencing `RushDuel.AnnounceFusionMaterialCode`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.AnnounceFusionMaterialCode).

::: details Browse 6 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [The Noodle Art of Flavor Shift](/examples/rush-cards/120300053) | `120300053` | [Rush/Scripts/c120300053.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120300053.lua) | 1 |
| Variable Stellariser | `120277007` | [Rush/Scripts/c120277007.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120277007.lua) | 1 |
| Accel Wonder Dark | `120285005` | [Rush/Scripts/c120285005.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120285005.lua) | 1 |
| Rare Dragorite | `120294008` | [Rush/Scripts/c120294008.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120294008.lua) | 1 |
| Phantasm Maskmaster | `120271028` | [Rush/Scripts/c120271028.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120271028.lua) | 1 |
| Elemental HERO Prisma | `120272065` | [Rush/Scripts/c120272065.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120272065.lua) | 1 |

:::

## Script Examples

### The Noodle Art of Flavor Shift (`120300053`)

Source: [Rush/Scripts/c120300053.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120300053.lua)

```lua
		ec=mg:GetFirst()
	end
	local ac=RD.AnnounceFusionMaterialCode(tp,ec,tc)
	Duel.SetTargetParam(ac)
	Duel.SetOperationInfo(0,CATEGORY_ANNOUNCE,nil,0,tp,0)
```

### Variable Stellariser (`120277007`)

Source: [Rush/Scripts/c120277007.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120277007.lua)

```lua
	if chk==0 then return true end
	local tc=e:GetLabelObject()
	local ac=RD.AnnounceFusionMaterialCode(tp,e:GetHandler(),tc)
	Duel.SetTargetParam(ac)
	Duel.SetOperationInfo(0,CATEGORY_ANNOUNCE,nil,0,tp,0)
```

### Accel Wonder Dark (`120285005`)

Source: [Rush/Scripts/c120285005.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120285005.lua)

```lua
	if chk==0 then return true end
	local tc=e:GetLabelObject()
	local ac=RD.AnnounceFusionMaterialCode(tp,e:GetHandler(),tc)
	Duel.SetTargetParam(ac)
	Duel.SetOperationInfo(0,CATEGORY_ANNOUNCE,nil,0,tp,0)
```
