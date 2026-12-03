# RushDuel.RitualCheckAdditionalLevel

Alias: `RD.RitualCheckAdditionalLevel`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.RitualCheckAdditionalLevel(c, rc)
```

## Description

Returns the smaller available Ritual Level for c when used for rc. Reads both halves of GetRitualLevel's packed value, using the lower half alone when no second value is present.

### Upstream source comment

```text
仪式召唤 - 使用等级
```


## Source

[`Rush/Utilities/RDRitual.lua:91`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L91)

```lua
function RushDuel.RitualCheckAdditionalLevel(c, rc)
	local raw_level = c:GetRitualLevel(rc)
	local lv1 = raw_level&0xffff
	local lv2 = raw_level>>16
	if lv2 > 0 then
		return math.min(lv1, lv2)
	else
		return lv1
	end
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.GetRitualMaterialGetter`](/rush/api/functions/RushDuel/GetRitualMaterialGetter).

```lua
return RushDuel.RitualCheckAdditionalLevel
```

[Read the call in RDRitual.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L85)
