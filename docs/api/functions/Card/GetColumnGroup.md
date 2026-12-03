# Card.GetColumnGroup

## Signature

```lua
Card.GetColumnGroup(Card c) -> Group
```

## Description

Returns a Group containing cards in the same column as c.
This MDPro4/YGOPro binding only takes c. It uses c's current on-field column, including related Monster Zones, Spell & Trap Zones, and Extra Monster Zone column relationships; if c is not on the field, the returned Group is empty.

## Parameters

- `c` `Card`

## Returns

- `Group`

## Source

- [`libcard.cpp:3481`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3481)
- [`Define/def.lua:322`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L322)

## Used By

[Explore 52 Standard card scripts referencing `Card.GetColumnGroup`](/tools/script-explorer?format=standard&mode=code&q=Card.GetColumnGroup).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Vanquish Soul Trinity Burst | `53330789` | [Scripts/c53330789.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c53330789.lua) | 2 |
| Angelechy Bastion | `28904860` | [Scripts/c28904860.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c28904860.lua) | 1 |
| Sprind the Irondash Dragon | `1906812` | [Scripts/c1906812.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c1906812.lua) | 1 |
| Imposter Shift | `89027418` | [Scripts/c89027418.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c89027418.lua) | 1 |
| Wattkingdom | `41790641` | [Scripts/c41790641.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c41790641.lua) | 1 |
| Distrust Paranoia | `81965543` | [Scripts/c81965543.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c81965543.lua) | 3 |
| S-Force Signify | `19951423` | [Scripts/c19951423.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c19951423.lua) | 1 |
| Parallel Panzer | `93394164` | [Scripts/c93394164.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c93394164.lua) | 3 |
| Solving for Pendulum | `5208118` | [Scripts/c5208118.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c5208118.lua) | 1 |
| S-Force Nightchaser | `20515672` | [Scripts/c20515672.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c20515672.lua) | 2 |
| S-Force Rappa Chiyomaru | `22180094` | [Scripts/c22180094.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c22180094.lua) | 2 |
| Shelrokket Dragon | `5087128` | [Scripts/c5087128.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c5087128.lua) | 2 |
| Angelechy Destrier | `55393975` | [Scripts/c55393975.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c55393975.lua) | 1 |
| Vanquish Soul Razen | `29302858` | [Scripts/c29302858.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c29302858.lua) | 2 |
| Vanquish Soul Pantera | `66401502` | [Scripts/c66401502.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c66401502.lua) | 2 |
| Junora the Power Patron of Tuning | `5914858` | [Scripts/c5914858.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c5914858.lua) | 2 |
| Bomber Place | `71750854` | [Scripts/c71750854.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c71750854.lua) | 2 |
| Thunder Ball | `84813516` | [Scripts/c84813516.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c84813516.lua) | 2 |
| S-Force Lapcewell | `27383719` | [Scripts/c27383719.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c27383719.lua) | 1 |
| Mekk-Knight Red Moon | `56809158` | [Scripts/c56809158.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c56809158.lua) | 1 |
| S-Force Orrafist | `95974848` | [Scripts/c95974848.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c95974848.lua) | 1 |
| Mekk-Knight Spectrum Supreme | `38502358` | [Scripts/c38502358.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c38502358.lua) | 1 |
| Bingo! | `99505609` | [Scripts/c99505609.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c99505609.lua) | 2 |
| Prey of the Jirai Gumo | `33055499` | [Scripts/c33055499.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c33055499.lua) | 1 |

:::

## Script Examples

### Vanquish Soul Trinity Burst (`53330789`)

Source: [Scripts/c53330789.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c53330789.lua)

```lua
		Duel.Hint(HINT_SELECTMSG,tp,HINTMSG_SPSUMMON)
		local tg=g:SelectSubGroup(tp,aux.dncheck,false,1,max)
		local rg=tc:GetColumnGroup():Filter(Card.IsControler,nil,1-tp)
		local fid=c:GetFieldID()
		local sg=Group.CreateGroup()
```

### Angelechy Bastion (`28904860`)

Source: [Scripts/c28904860.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c28904860.lua)

```lua
function s.rmtg(e,tp,eg,ep,ev,re,r,rp,chk,chkc)
	local c=e:GetHandler()
	local g=c:GetColumnGroup()
	if chkc then return chkc:IsLocation(LOCATION_ONFIELD) and s.rmfilter(chkc,g) and chkc~=c end
	if chk==0 then return Duel.IsExistingTarget(s.rmfilter,tp,LOCATION_ONFIELD,LOCATION_ONFIELD,1,c,g) end
```

### Sprind the Irondash Dragon (`1906812`)

Source: [Scripts/c1906812.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c1906812.lua)

```lua
	Duel.MoveSequence(c,seq)
	if c:GetSequence()==seq then
		local g=c:GetColumnGroup():Filter(Card.IsFaceup,nil)
		if g:GetCount()>0 and Duel.SelectYesNo(tp,aux.Stringid(1906812,2)) then
			Duel.BreakEffect()
```
