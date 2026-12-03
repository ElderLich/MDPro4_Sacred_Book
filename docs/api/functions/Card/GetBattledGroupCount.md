# Card.GetBattledGroupCount

## Signature

```lua
Card.GetBattledGroupCount(Card c) -> int
```

## Description

Returns the number of cards currently recorded in c's battled-cards set.

## Parameters

- `c` `Card`

## Returns

- `int`

## Source

- [`libcard.cpp:3591`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3591)
- [`Define/def.lua:972`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L972)

## Used By

[Explore 10 Standard card scripts referencing `Card.GetBattledGroupCount`](/tools/script-explorer?format=standard&mode=code&q=Card.GetBattledGroupCount).

::: details Browse 10 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Ultimate Crystal Rainbow Dragon Overdrive](/examples/cards/84544192) | `84544192` | [Scripts/c84544192.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c84544192.lua) | 1 |
| Arrow of Regulus | `60439482` | [Scripts/c60439482.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c60439482.lua) | 1 |
| Timelord Progenitor Vorpgate | `67508932` | [Scripts/c67508932.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c67508932.lua) | 1 |
| Gladiator Beast Tamer Editor | `30864377` | [Scripts/c30864377.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c30864377.lua) | 1 |
| Heretical Phobos Covos | `76078185` | [Scripts/c76078185.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c76078185.lua) | 1 |
| Archfiend Black Skull Dragon | `45349196` | [Scripts/c45349196.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c45349196.lua) | 1 |
| Phantasm Spiral Wave | `1197847` | [Scripts/c1197847.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c1197847.lua) | 1 |
| Frightfur Kraken | `40636712` | [Scripts/c40636712.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c40636712.lua) | 1 |
| Hi-Five the Sky | `91677585` | [Scripts/c91677585.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c91677585.lua) | 1 |
| Turbo Booster | `60187739` | [Scripts/c60187739.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c60187739.lua) | 1 |

:::

## Script Examples

### Ultimate Crystal Rainbow Dragon Overdrive (`84544192`)

Source: [Scripts/c84544192.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c84544192.lua)

```lua
function s.tdcost(e,tp,eg,ep,ev,re,r,rp,chk)
	local c=e:GetHandler()
	if chk==0 then return c:GetBattledGroupCount()==0 and c:IsReleasable() end
	Duel.Release(c,REASON_COST)
end
```

### Arrow of Regulus (`60439482`)

Source: [Scripts/c60439482.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c60439482.lua)

```lua
end
function s.desfilter(c)
	return c:GetBattledGroupCount()>0
end
function s.target(e,tp,eg,ep,ev,re,r,rp,chk)
```

### Timelord Progenitor Vorpgate (`67508932`)

Source: [Scripts/c67508932.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c67508932.lua)

```lua
function c67508932.rmcond(e,tp,eg,ep,ev,re,r,rp)
	local c=e:GetHandler()
	return aux.dsercon(e,tp,eg,ep,ev,re,r,rp) and c:IsSummonLocation(LOCATION_EXTRA) and c:GetBattledGroupCount()>0
end
function c67508932.rmtg(e,tp,eg,ep,ev,re,r,rp,chk)
```
