# Card.IsCanChangePosition

## Signature

```lua
Card.IsCanChangePosition(Card c) -> bool
```

## Description

Checks the core's effect-specific position-change capability for c.
In this MDPro4/YGOPro core, that helper returns false for Link Monsters and true for other cards; it does not perform the broader manual battle-position-change checks.

## Parameters

- `c` `Card`

## Returns

- `bool`

## Source

- [`libcard.cpp:3691`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3691)
- [`Define/def.lua:1632`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1632)

## Guided Examples

Learn how to use this function in context:

- [Battle Position Effects](/learn/battle-position-effects)

## Used By

[Explore 159 Standard card scripts referencing `Card.IsCanChangePosition`](/tools/script-explorer?format=standard&mode=code&q=Card.IsCanChangePosition).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Power Tool Braver Dragon | `63265554` | [Scripts/c63265554.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c63265554.lua) | 1 |
| Ghostrick Garden | `91488070` | [Scripts/c91488070.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c91488070.lua) | 1 |
| Mimighoul Maker | `13204145` | [Scripts/c13204145.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c13204145.lua) | 2 |
| Ghostrick Art | `27872075` | [Scripts/c27872075.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c27872075.lua) | 1 |
| Arbitration of White | `57964143` | [Scripts/c57964143.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c57964143.lua) | 1 |
| VARefar, the Judge of Ball | `19743887` | [Scripts/c19743887.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c19743887.lua) | 1 |
| Amaze Attraction Thrill Train | `36591747` | [Scripts/c36591747.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c36591747.lua) | 1 |
| Performapal Corn | `33103459` | [Scripts/c33103459.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c33103459.lua) | 1 |
| Poissonniere de Nouvelles | `46485778` | [Scripts/c46485778.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c46485778.lua) | 3 |
| Lancea, Ancestral Dragon of the Ice Mountain | `96402918` | [Scripts/c96402918.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c96402918.lua) | 1 |
| Ritual Beast Inheritance | `22501005` | [Scripts/c22501005.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c22501005.lua) | 1 |
| Epurrely Beauty | `98049934` | [Scripts/c98049934.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c98049934.lua) | 2 |
| Unchained Zealot - Kamra | `68625623` | [Scripts/c68625623.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c68625623.lua) | 2 |
| Cyberse Enchanter | `60279710` | [Scripts/c60279710.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c60279710.lua) | 3 |
| Goblin Freefall Squad | `85123771` | [Scripts/c85123771.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c85123771.lua) | 1 |
| Artmage Diactorus | `27184601` | [Scripts/c27184601.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c27184601.lua) | 1 |
| Borrelguard Dragon | `68987122` | [Scripts/c68987122.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c68987122.lua) | 1 |
| Doll Hammer | `44088353` | [Scripts/c44088353.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c44088353.lua) | 2 |
| Vanquish Soul Jiaolong | `9091064` | [Scripts/c9091064.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c9091064.lua) | 2 |
| The Phantom Knights of Umbrage Veil | `85257384` | [Scripts/c85257384.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c85257384.lua) | 1 |
| Gagaga Escape | `9591819` | [Scripts/c9591819.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c9591819.lua) | 1 |
| Riot's Reason | `51612489` | [Scripts/c51612489.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c51612489.lua) | 2 |
| Number 3: Cicada King | `4997565` | [Scripts/c4997565.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c4997565.lua) | 1 |
| Digital Bug Scaradiator | `12615446` | [Scripts/c12615446.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c12615446.lua) | 3 |

:::

## Script Examples

### Power Tool Braver Dragon (`63265554`)

Source: [Scripts/c63265554.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c63265554.lua)

```lua
	local tc=Duel.GetFirstTarget()
	if not tc:IsRelateToEffect(e) then return end
	local b1=tc:IsCanChangePosition()
	local b2=aux.NegateMonsterFilter(tc)
	local op=-1
```

### Ghostrick Garden (`91488070`)

Source: [Scripts/c91488070.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c91488070.lua)

```lua
function s.posfilter(c)
	if not c:IsSetCard(0x8d) then return false end
	if c:IsPosition(POS_FACEUP_ATTACK+POS_FACEDOWN_DEFENSE) then return c:IsCanChangePosition() end
	return c:IsPosition(POS_FACEUP_DEFENSE) and c:IsCanTurnSet()
end
```

### Mimighoul Maker (`13204145`)

Source: [Scripts/c13204145.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c13204145.lua)

```lua
	local tc=Duel.GetFirstTarget()
	if tc:IsRelateToEffect(e) and tc:IsType(TYPE_MONSTER) then
		if tc:IsPosition(POS_FACEUP_ATTACK) and tc:IsCanChangePosition() then
			Duel.ChangePosition(tc,POS_FACEUP_DEFENCE)
		elseif tc:IsPosition(POS_FACEUP_DEFENCE) and tc:IsCanChangePosition() then
```
