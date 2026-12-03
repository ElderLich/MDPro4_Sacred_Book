# Card.GetOverlayCount

## Signature

```lua
Card.GetOverlayCount(Card c) -> int
```

## Description

Returns the number of current Xyz Materials attached to c.

## Parameters

- `c` `Card`

## Returns

- `int`

## Source

- [`libcard.cpp:3583`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3583)
- [`Define/def.lua:923`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L923)

## Guided Examples

Learn how to use this function in context:

- [Xyz Procedure Guide](/learn/xyz-procedure)

## Used By

[Explore 84 Standard card scripts referencing `Card.GetOverlayCount`](/tools/script-explorer?format=standard&mode=code&q=Card.GetOverlayCount).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Performage Cup Tricker](/examples/cards/6812770) | `6812770` | [Scripts/c6812770.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c6812770.lua) | 2 |
| Galaxy-Eyes Photon Dragon | `93717133` | [Scripts/c93717133.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c93717133.lua) | 1 |
| The Phantom Knights' Rank-Up-Magic Launch | `3298689` | [Scripts/c3298689.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c3298689.lua) | 1 |
| Mimighoul Throne | `42940335` | [Scripts/c42940335.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c42940335.lua) | 1 |
| Joyous Melffys | `53054164` | [Scripts/c53054164.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c53054164.lua) | 1 |
| Number 93: Utopia Kaiser | `23187256` | [Scripts/c23187256.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c23187256.lua) | 2 |
| Laevatein, Generaider Boss of Shadows | `74615388` | [Scripts/c74615388.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c74615388.lua) | 1 |
| Traptrix Pinguicula | `1688285` | [Scripts/c1688285.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c1688285.lua) | 1 |
| Full Armored Dark Knight Lancer | `67630394` | [Scripts/c67630394.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c67630394.lua) | 1 |
| Overlay Network | `67378935` | [Scripts/c67378935.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c67378935.lua) | 1 |
| Number S38: Titanic Galaxy | `16110708` | [Scripts/c16110708.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c16110708.lua) | 1 |
| Number 79: Battlin' Boxer Nova Kaiser | `71921856` | [Scripts/c71921856.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c71921856.lua) | 1 |
| Evoltile Megachirella | `13046291` | [Scripts/c13046291.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c13046291.lua) | 1 |
| Number C5: Chaos Chimera Dragon | `69757518` | [Scripts/c69757518.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c69757518.lua) | 1 |
| Bujin Regalia - The Jewel | `63049052` | [Scripts/c63049052.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c63049052.lua) | 1 |
| Number C79: Battlin' Boxer General Kaiser | `10300821` | [Scripts/c10300821.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c10300821.lua) | 1 |
| Mereologic Aggregator | `9940036` | [Scripts/c9940036.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c9940036.lua) | 2 |
| Melffy Mommy | `76833149` | [Scripts/c76833149.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c76833149.lua) | 2 |
| Expurrely Happiness | `51822687` | [Scripts/c51822687.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c51822687.lua) | 2 |
| Springans Merrymaker | `48285768` | [Scripts/c48285768.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c48285768.lua) | 1 |
| Transcendosaurus Drillygnathus | `30128445` | [Scripts/c30128445.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c30128445.lua) | 1 |
| Rank-Up-Magic Revolution Force | `43476205` | [Scripts/c43476205.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c43476205.lua) | 1 |
| Galaxy-Eyes Antimatter Dragon | `92517928` | [Scripts/c92517928.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c92517928.lua) | 2 |
| Tantrum Toddler | `7020743` | [Scripts/c7020743.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c7020743.lua) | 2 |

:::

## Script Examples

### Performage Cup Tricker (`6812770`)

Source: [Scripts/c6812770.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c6812770.lua)

```lua
end
function s.filter(c)
	return c:IsFaceup() and c:IsType(TYPE_XYZ) and c:GetOverlayCount()>0
end
function s.sptg(e,tp,eg,ep,ev,re,r,rp,chk,chkc)
```

### Galaxy-Eyes Photon Dragon (`93717133`)

Source: [Scripts/c93717133.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c93717133.lua)

```lua
	local g=Group.FromCards(c,tc)
	local mcount=0
	if tc:IsFaceup() then mcount=tc:GetOverlayCount() end
	if Duel.Remove(g,0,REASON_EFFECT+REASON_TEMPORARY)~=0 then
		local og=Duel.GetOperatedGroup()
```

### The Phantom Knights' Rank-Up-Magic Launch (`3298689`)

Source: [Scripts/c3298689.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c3298689.lua)

```lua
function c3298689.filter1(c,e,tp)
	local rk=c:GetRank()
	return rk>0 and c:IsFaceup() and c:IsAttribute(ATTRIBUTE_DARK) and c:GetOverlayCount()==0
		and Duel.IsExistingMatchingCard(c3298689.filter2,tp,LOCATION_EXTRA,0,1,nil,e,tp,c,c:GetRank()+1)
		and aux.MustMaterialCheck(c,tp,EFFECT_MUST_BE_XMATERIAL)
```
