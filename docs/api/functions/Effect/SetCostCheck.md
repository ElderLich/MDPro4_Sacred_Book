# Effect.SetCostCheck

## Signature

```lua
Effect.SetCostCheck(Effect e, bool b) -> void
```

## Description

Sets e's cost-check flag to b.

## Parameters

- `e` `Effect`
- `b` `bool`

## Source

- [`libeffect.cpp:660`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libeffect.cpp#L660)
- [`Define/def.lua:3816`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3816)

## Used By

[Explore 4 Standard card scripts referencing `Effect.SetCostCheck`](/tools/script-explorer?format=standard&mode=code&q=Effect.SetCostCheck).

::: details Browse 4 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Kewl Tune Playlist | `40847034` | [Scripts/c40847034.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c40847034.lua) | 2 |
| Kewl Tune Loudness War | `41069676` | [Scripts/c41069676.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c41069676.lua) | 2 |
| Destiny HERO - Diamond Dude | `13093792` | [Scripts/c13093792.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c13093792.lua) | 2 |
| Serial Spell | `49398568` | [Scripts/c49398568.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c49398568.lua) | 2 |

:::

## Script Examples

### Kewl Tune Playlist (`40847034`)

Source: [Scripts/c40847034.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c40847034.lua)

```lua
		if tg then
			local cchk=e:IsCostChecked()
			e:SetCostCheck(false)
			tg(e,tp,eg,ep,ev,re,r,rp,1)
			e:SetCostCheck(cchk)
```

### Kewl Tune Loudness War (`41069676`)

Source: [Scripts/c41069676.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c41069676.lua)

```lua
	if tg then
		local cchk=e:IsCostChecked()
		e:SetCostCheck(false)
		tg(e,tp,eg,ep,ev,re,r,rp,1)
		e:SetCostCheck(cchk)
```

### Destiny HERO - Diamond Dude (`13093792`)

Source: [Scripts/c13093792.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c13093792.lua)

```lua
	local ftg=ae:GetTarget()
	if chk==0 then
		e:SetCostCheck(false)
		return not ftg or ftg(e,tp,eg,ep,ev,re,r,rp,chk)
	end
```
