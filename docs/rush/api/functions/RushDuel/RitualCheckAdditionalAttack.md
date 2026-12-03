# RushDuel.RitualCheckAdditionalAttack

Alias: `RD.RitualCheckAdditionalAttack`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.RitualCheckAdditionalAttack(c, rc)
```

## Description

Returns the material's current ATK capped at MAX_PARAMETER for the partial-selection sum.

### Upstream source comment

```text
仪式召唤 - 使用攻击力
```


## Source

[`Rush/Utilities/RDRitual.lua:102`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L102)

```lua
function RushDuel.RitualCheckAdditionalAttack(c, rc)
	local x = c:GetAttack()
	if x > MAX_PARAMETER then
		return MAX_PARAMETER
	else
		return x
	end
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.GetRitualMaterialGetter`](/rush/api/functions/RushDuel/GetRitualMaterialGetter).

```lua
return RushDuel.RitualCheckAdditionalAttack
```

[Read the call in RDRitual.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRitual.lua#L87)
