# Card.GetRank

## Signature

```lua
Card.GetRank(Card c) -> int
```

## Description

Returns c's current Rank.
Non-Xyz cards return 0. Xyz Monsters outside the Monster Zone return their original Rank; in the Monster Zone, Rank-changing effects are applied and the result is at least 1.

## Parameters

- `c` `Card`

## Returns

- `int`

## Source

- [`libcard.cpp:3460`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3460)
- [`Define/def.lua:205`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L205)

## Guided Examples

Learn how to use this function in context:

- [Min/Max Stat Card Selection](/learn/min-max-stat-selection)

## Used By

[Explore 102 Standard card scripts referencing `Card.GetRank`](/tools/script-explorer?format=standard&mode=code&q=Card.GetRank).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Resurgam Xyz](/examples/cards/49082032) | `49082032` | [Scripts/c49082032.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c49082032.lua) | 2 |
| Phantom Knights' Rank-Up-Magic Force | `88504133` | [Scripts/c88504133.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c88504133.lua) | 6 |
| Rank-Up-Magic Astral Force | `45950291` | [Scripts/c45950291.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c45950291.lua) | 3 |
| Grandpa Demetto | `44190146` | [Scripts/c44190146.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c44190146.lua) | 2 |
| The Phantom Knights' Rank-Up-Magic Requiem | `62104532` | [Scripts/c62104532.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c62104532.lua) | 2 |
| Purrelyeap!? | `82983267` | [Scripts/c82983267.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c82983267.lua) | 2 |
| Purrely Sharely!? | `10780049` | [Scripts/c10780049.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c10780049.lua) | 2 |
| Raider's Knight | `28781003` | [Scripts/c28781003.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c28781003.lua) | 2 |
| Rank-Up-Magic Zexal Force | `36224040` | [Scripts/c36224040.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c36224040.lua) | 2 |
| The Phantom Knights' Rank-Up-Magic Launch | `3298689` | [Scripts/c3298689.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c3298689.lua) | 3 |
| Chaos Barian's Change | `18016631` | [Scripts/c18016631.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c18016631.lua) | 2 |
| Number 93: Utopia Kaiser | `23187256` | [Scripts/c23187256.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c23187256.lua) | 1 |
| Infernoid Piaty | `25811989` | [Scripts/c25811989.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c25811989.lua) | 1 |
| V Umbral Horror | `39053882` | [Scripts/c39053882.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c39053882.lua) | 3 |
| Rank-Up-Magic Numeron Force | `48333324` | [Scripts/c48333324.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c48333324.lua) | 2 |
| DoomZ Command "D.O.O.M.D.U.R.G." | `68831625` | [Scripts/c68831625.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c68831625.lua) | 1 |
| Tellarknight Ptolemaeus | `18326736` | [Scripts/c18326736.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c18326736.lua) | 2 |
| Rank-Up-Magic Argent Chaos Force | `94220427` | [Scripts/c94220427.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c94220427.lua) | 2 |
| Infernoid Attondel | `88301393` | [Scripts/c88301393.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c88301393.lua) | 1 |
| Xyz Revive Splash | `32764863` | [Scripts/c32764863.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c32764863.lua) | 2 |
| Infernoid Seitsemas | `51316684` | [Scripts/c51316684.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c51316684.lua) | 1 |
| Chronomaly Esperanza Glyph | `50797682` | [Scripts/c50797682.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c50797682.lua) | 2 |
| Sharv Sarga | `75728539` | [Scripts/c75728539.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c75728539.lua) | 1 |
| Outrigger Extension | `96462121` | [Scripts/c96462121.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c96462121.lua) | 2 |

:::

## Script Examples

### Resurgam Xyz (`49082032`)

Source: [Scripts/c49082032.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c49082032.lua)

```lua
	return c:IsFaceup() and c:IsType(TYPE_XYZ)
		and aux.MustMaterialCheck(c,tp,EFFECT_MUST_BE_XMATERIAL)
		and Duel.IsExistingMatchingCard(c49082032.spfilter2,tp,LOCATION_EXTRA,0,1,nil,e,tp,c,c:GetRace(),c:GetRank()+1)
end
function c49082032.spfilter2(c,e,tp,mc,race,rk)
```

### Phantom Knights' Rank-Up-Magic Force (`88504133`)

Source: [Scripts/c88504133.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c88504133.lua)

```lua
function c88504133.cefilter(c,tc,ct,e,tp)
	if not c:IsType(TYPE_XYZ) then return false end
	local r=c:GetRank()-tc:GetRank()
	return c:IsSetCard(0xba,0x10db,0x2073)
		and tc:IsCanBeXyzMaterial(c) and r>0 and ct>=r
```

### Rank-Up-Magic Astral Force (`45950291`)

Source: [Scripts/c45950291.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c45950291.lua)

```lua
end
function c45950291.cfilter(c,rk)
	return c:IsFaceup() and c:GetRank()>rk
end
function c45950291.filter1(c,e,tp)
```
