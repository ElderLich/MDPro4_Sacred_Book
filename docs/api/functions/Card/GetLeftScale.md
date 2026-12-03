# Card.GetLeftScale

## Signature

```lua
Card.GetLeftScale(Card c) -> int
```

## Description

Returns c's current left Pendulum Scale value.
While c is in a Pendulum Zone, the core applies EFFECT_UPDATE_LSCALE and EFFECT_CHANGE_LSCALE modifiers. Outside a Pendulum Zone, it returns the card-data left scale.

## Parameters

- `c` `Card`

## Returns

- `int` - Current left Pendulum Scale value.

## Source

- [`libcard.cpp:3467`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3467)
- [`Define/def.lua:246`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L246)

## Guided Examples

Learn how to use this function in context:

- [Pendulum Procedure Guide](/learn/pendulum-procedure)

## Used By

[Explore 26 Standard card scripts referencing `Card.GetLeftScale`](/tools/script-explorer?format=standard&mode=code&q=Card.GetLeftScale).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Astrograph Sorcerer, the Starfrost Magician](/examples/cards/48171151) | `48171151` | [Scripts/c48171151.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c48171151.lua) | 1 |
| [Pendulum Evolution](/examples/cards/55795155) | `55795155` | [Scripts/c55795155.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c55795155.lua) | 2 |
| [D/D/D/D Super-Dimensional Sovereign Emperor Zero Paradox](/examples/cards/97417863) | `97417863` | [Scripts/c97417863.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c97417863.lua) | 1 |
| Performage Ball Balancer | `92530005` | [Scripts/c92530005.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c92530005.lua) | 2 |
| Zefraath | `29432356` | [Scripts/c29432356.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c29432356.lua) | 3 |
| PenduLuMoon | `66150724` | [Scripts/c66150724.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c66150724.lua) | 2 |
| Performage Wind Drainer | `70417076` | [Scripts/c70417076.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c70417076.lua) | 3 |
| Speedroid Passinglider | `26420373` | [Scripts/c26420373.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c26420373.lua) | 2 |
| Solving for Pendulum | `5208118` | [Scripts/c5208118.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c5208118.lua) | 1 |
| D/D Savant Kepler | `11609969` | [Scripts/c11609969.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c11609969.lua) | 5 |
| Performapal Popperup | `11481610` | [Scripts/c11481610.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c11481610.lua) | 1 |
| D/D Savant Galilei | `74605254` | [Scripts/c74605254.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c74605254.lua) | 5 |
| Harmonic Oscillation | `31531170` | [Scripts/c31531170.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c31531170.lua) | 2 |
| D/D Scale Surveyor | `42382265` | [Scripts/c42382265.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c42382265.lua) | 1 |
| Soul Pendulum | `34884015` | [Scripts/c34884015.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c34884015.lua) | 1 |
| Dharma-Eye Magician | `88757791` | [Scripts/c88757791.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c88757791.lua) | 3 |
| Wisdom-Eye Magician | `72714461` | [Scripts/c72714461.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c72714461.lua) | 1 |
| Pendulum Scale | `17885118` | [Scripts/c17885118.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c17885118.lua) | 2 |
| Metrognome | `26638543` | [Scripts/c26638543.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c26638543.lua) | 5 |
| Performapal Parrotrio | `56675280` | [Scripts/c56675280.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c56675280.lua) | 2 |
| Zefra Path | `5255013` | [Scripts/c5255013.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c5255013.lua) | 1 |
| Performapal Trumpanda | `32787239` | [Scripts/c32787239.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c32787239.lua) | 2 |
| Pendulum Shift | `69982329` | [Scripts/c69982329.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c69982329.lua) | 1 |
| Mild Turkey | `47558785` | [Scripts/c47558785.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c47558785.lua) | 3 |

:::

## Script Examples

### Astrograph Sorcerer, the Starfrost Magician (`48171151`)

Source: [Scripts/c48171151.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c48171151.lua)

```lua
end
function s.pfilter(c,tp)
	return c:IsType(TYPE_PENDULUM) and not c:IsCode(id) and c:GetLeftScale()==1
		and not c:IsForbidden() and c:CheckUniqueOnField(tp)
end
```

### Pendulum Evolution (`55795155`)

Source: [Scripts/c55795155.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c55795155.lua)

```lua
		Duel.RegisterEffect(e1,tp)
		local eset={e1}
		local lscale=lpz:GetLeftScale()
		local rscale=rpz:GetRightScale()
		if lscale>rscale then lscale,rscale=rscale,lscale end
```

### D/D/D/D Super-Dimensional Sovereign Emperor Zero Paradox (`97417863`)

Source: [Scripts/c97417863.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c97417863.lua)

```lua
	local pg=Duel.GetFieldGroup(tp,LOCATION_PZONE,0)
	if #pg==0 then return false end
	local pval=pg:GetSum(Card.GetLeftScale)
	local g=eg:Filter(c97417863.cfilter,nil,tp)
	local lv=g:GetSum(Card.GetLevel)
```
