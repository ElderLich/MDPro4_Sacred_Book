# Duel.CheckChainUniqueness

## Signature

```lua
Duel.CheckChainUniqueness() -> bool
```

## Description

Checks whether all current Chain Links have different handler card codes.

## Returns

- `bool`

## Source

- [`libduel.cpp:5069`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5069)
- [`Define/def.lua:3483`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3483)

## Used By

[Explore 8 Standard card scripts referencing `Duel.CheckChainUniqueness`](/tools/script-explorer?format=standard&mode=code&q=Duel.CheckChainUniqueness).

::: details Browse 8 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Lightning Punisher | `45023678` | [Scripts/c45023678.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c45023678.lua) | 1 |
| Iris, the Earth Mother | `9628664` | [Scripts/c9628664.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c9628664.lua) | 1 |
| Surprise Chain | `70491413` | [Scripts/c70491413.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c70491413.lua) | 1 |
| Mystical Wind Typhoon | `63516460` | [Scripts/c63516460.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c63516460.lua) | 1 |
| Miraculous Rebirth | `37011715` | [Scripts/c37011715.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c37011715.lua) | 1 |
| Chain Summoning | `9952083` | [Scripts/c9952083.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c9952083.lua) | 1 |
| Accumulated Fortune | `98444741` | [Scripts/c98444741.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c98444741.lua) | 1 |
| Chain Strike | `91623717` | [Scripts/c91623717.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c91623717.lua) | 1 |

:::

## Script Examples

### Lightning Punisher (`45023678`)

Source: [Scripts/c45023678.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c45023678.lua)

```lua
	if ct==1 then
		e:SetLabel(0)
	elseif not Duel.CheckChainUniqueness() then
		e:SetLabel(2)
	elseif ct>=3 and e:GetLabel()~=2 then
```

### Iris, the Earth Mother (`9628664`)

Source: [Scripts/c9628664.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c9628664.lua)

```lua
	if ct==1 then
		e:SetLabel(0)
	elseif not Duel.CheckChainUniqueness() then
		e:SetLabel(2)
	elseif ct>=3 and e:GetLabel()~=2 then
```

### Surprise Chain (`70491413`)

Source: [Scripts/c70491413.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c70491413.lua)

```lua
end
function c70491413.condition(e,tp,eg,ep,ev,re,r,rp)
	return Duel.GetCurrentChain()>0 and Duel.CheckChainUniqueness()
end
function c70491413.target(e,tp,eg,ep,ev,re,r,rp,chk)
```
