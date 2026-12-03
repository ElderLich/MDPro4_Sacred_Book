# Auxiliary.RitualUltimateOperation

## Signature

```lua
Auxiliary.RitualUltimateOperation(function|nil filter, function level_function, string greater_or_equal, int summon_location, function|nil grave_filter, function|nil mat_filter, function|nil extra_operation) -> function
```

## Description

Returns the operation function for configurable Ritual Summon effects. It selects the Ritual Monster and materials, releases or banishes the materials, Special Summons the monster, and runs extra callbacks.

## Parameters

- `filter` `function|nil`
- `level_function` `function`
- `greater_or_equal` `string`
- `summon_location` `int`
- `grave_filter` `function|nil`
- `mat_filter` `function|nil`
- `extra_operation` `function|nil`

## Returns

- `function` - Operation function for a configurable Ritual Summon effect.

## Source

- `Utilities/procedure.lua:1860`

## Guided Examples

Learn how to use this function in context:

- [Ritual Summon Choices](/learn/ritual-summon-choices)

## Used By

Generated from the local `Scripts/` folder and `cards.cdb`.

- Detected in **3** indexed script(s).
- Search this function in the [Script Explorer](/tools/script-explorer?format=standard&mode=code&q=Auxiliary.RitualUltimateOperation) with `Auxiliary.RitualUltimateOperation`.

| Card | ID | Script | Detected Calls |
| --- | ---: | --- | ---: |
| [Stars Align Above the Shrine](/examples/cards/15306543) | `15306543` | [Scripts/c15306543.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c15306543.lua) | 1 |
| [Mitsurugi Magatama](/examples/cards/76725398) | `76725398` | [Scripts/c76725398.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c76725398.lua) | 1 |
| Marincess Reef Lagoon | `92322106` | [Scripts/c92322106.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c92322106.lua) | 1 |

## Script Examples

### Stars Align Above the Shrine (`15306543`)

Source: [Scripts/c15306543.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c15306543.lua)

```lua
	e2:SetCountLimit(1)
	e2:SetTarget(aux.RitualUltimateTarget(table.unpack(t)))
	e2:SetOperation(aux.RitualUltimateOperation(table.unpack(t)))
	c:RegisterEffect(e2)
	--retrieve/sset, on bounce
```

### Mitsurugi Magatama (`76725398`)

Source: [Scripts/c76725398.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c76725398.lua)

```lua
		end
	elseif e:GetLabel()==2 then
		aux.RitualUltimateOperation(s.ritual_filter,Card.GetLevel,"Greater",LOCATION_HAND,nil,s.mfilter)(e,tp,eg,ep,ev,re,r,rp)
	end
end
```

### Marincess Reef Lagoon (`92322106`)

Source: [Scripts/c92322106.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c92322106.lua)

```lua
	e3:SetCost(s.ritcost)
	e3:SetTarget(aux.RitualUltimateTarget(s.ritfilter,Card.GetLevel,"Greater",LOCATION_HAND,s.gyfilter,s.nomat))
	e3:SetOperation(aux.RitualUltimateOperation(s.ritfilter,Card.GetLevel,"Greater",LOCATION_HAND,s.gyfilter,s.nomat))
	c:RegisterEffect(e3)
end
```
