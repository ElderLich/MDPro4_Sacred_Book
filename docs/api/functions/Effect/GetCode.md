# Effect.GetCode

## Signature

```lua
Effect.GetCode(Effect e) -> int
```

## Description

Returns e's effect code.

## Parameters

- `e` `Effect`

## Returns

- `int`

## Source

- [`libeffect.cpp:635`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libeffect.cpp#L635)
- [`Define/def.lua:3678`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3678)

## Used By

Shared method names are attributed using the namespace or evidence of the receiver's type in the Lua source. [Search all uses of `GetCode`, including unresolved receivers](/tools/script-explorer?format=standard&mode=code&q=GetCode).

[Explore 8 Standard card scripts referencing `Effect.GetCode`](/tools/script-explorer?format=standard&mode=code&q=Effect.GetCode).

::: details Browse 8 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Wattkingdom | `41790641` | [Scripts/c41790641.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c41790641.lua) | 2 |
| Bait Doll | `7165085` | [Scripts/c7165085.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c7165085.lua) | 1 |
| Play the Diabell | `39881252` | [Scripts/c39881252.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c39881252.lua) | 1 |
| Liberator Eto | `24643913` | [Scripts/c24643913.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c24643913.lua) | 2 |
| Guiding Ariadne | `98301564` | [Scripts/c98301564.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c98301564.lua) | 2 |
| By Order of the Emperor | `35011819` | [Scripts/c35011819.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c35011819.lua) | 1 |
| Pulling the Rug | `34717238` | [Scripts/c34717238.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c34717238.lua) | 1 |
| Swallow Flip | `10651797` | [Scripts/c10651797.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c10651797.lua) | 1 |

:::

## Script Examples

### Wattkingdom (`41790641`)

Source: [Scripts/c41790641.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c41790641.lua)

```lua
end
function s.actlim(e,re,tp)
	if not re:IsActivated() or re:GetCode()~=EVENT_SUMMON_SUCCESS
		and re:GetCode()~=EVENT_SPSUMMON_SUCCESS then return end
	local rc=re:GetHandler()
```

### Bait Doll (`7165085`)

Source: [Scripts/c7165085.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c7165085.lua)

```lua
			local target=te:GetTarget()
			local operation=te:GetOperation()
			if te:GetCode()==EVENT_FREE_CHAIN and te:IsActivatable(tep)
				and (not condition or condition(te,tep,eg,ep,ev,re,r,rp))
				and (not cost or cost(te,tep,eg,ep,ev,re,r,rp,0))
```

### Play the Diabell (`39881252`)

Source: [Scripts/c39881252.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c39881252.lua)

```lua
function s.cfilter(c,re)
	if c:GetOriginalType()&(TYPE_SPELL+TYPE_TRAP)==0 or not re then return false end
	local recode=re:GetCode()
	return re:IsActivated()
		or recode==EFFECT_TRAP_ACT_IN_HAND
```
