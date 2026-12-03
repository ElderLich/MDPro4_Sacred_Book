# Card.IsEffectProperty

## Signature

```lua
Card.IsEffectProperty(Card c, function filter) -> bool
```

## Description

Checks whether c has an effect matching filter.

## Parameters

- `c` `Card`
- `filter` `function` - filter(Effect)

## Returns

- `bool`

## Source

- [`libcard.cpp:3566`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3566)
- [`Define/def.lua:833`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L833)

## Used By

[Explore 14 Standard card scripts referencing `Card.IsEffectProperty`](/tools/script-explorer?format=standard&mode=code&q=Card.IsEffectProperty).

::: details Browse 14 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Argostars - Giantslaying | `30964246` | [Scripts/c30964246.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c30964246.lua) | 1 |
| Arcana Force EX - The Chaos Ruler | `12686296` | [Scripts/c12686296.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c12686296.lua) | 1 |
| Super Critical | `51193716` | [Scripts/c51193716.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c51193716.lua) | 1 |
| Desperado Barrel Dragon | `76728962` | [Scripts/c76728962.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c76728962.lua) | 1 |
| Armor Wizard Pazoo | `56779694` | [Scripts/c56779694.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c56779694.lua) | 1 |
| Heosvarog the Mechanical Dawn | `8963089` | [Scripts/c8963089.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c8963089.lua) | 1 |
| Goddess of the Two Sides | `50915474` | [Scripts/c50915474.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c50915474.lua) | 1 |
| Candelato, the Phantom Beast of Light | `8315896` | [Scripts/c8315896.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c8315896.lua) | 1 |
| Arcana Force XIX - The Sun | `39761418` | [Scripts/c39761418.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c39761418.lua) | 2 |
| Arcana Spread | `76302448` | [Scripts/c76302448.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c76302448.lua) | 2 |
| Knight of Twin Swords | `13450581` | [Scripts/c13450581.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c13450581.lua) | 1 |
| Arcana Reading | `11819473` | [Scripts/c11819473.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c11819473.lua) | 1 |
| Dimension Dice | `47292920` | [Scripts/c47292920.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c47292920.lua) | 2 |
| Diced Dice | `93078761` | [Scripts/c93078761.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c93078761.lua) | 1 |

:::

## Script Examples

### Argostars - Giantslaying (`30964246`)

Source: [Scripts/c30964246.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c30964246.lua)

```lua
	return c:IsAllTypes(TYPE_CONTINUOUS|TYPE_TRAP) and c:IsFaceup() and
		(c:IsLocation(LOCATION_MZONE) or
			c:IsEffectProperty(aux.EffectCategoryFilter(CATEGORY_SPECIAL_SUMMON)) and
			(c:GetOriginalLevel()>0
			or bit.band(c:GetOriginalRace(),0x3fffffff)~=0
```

### Arcana Force EX - The Chaos Ruler (`12686296`)

Source: [Scripts/c12686296.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c12686296.lua)

```lua
end
function s.thfilter(c)
	return c:IsEffectProperty(aux.EffectPropertyFilter(EFFECT_FLAG_COIN)) and c:IsAbleToHand()
end
function s.coinop(e,tp,eg,ep,ev,re,r,rp)
```

### Super Critical (`51193716`)

Source: [Scripts/c51193716.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c51193716.lua)

```lua
--filter: card with a dice rolling effect
function s.thfilter(c)
	return c:IsEffectProperty(aux.EffectCategoryFilter(CATEGORY_DICE)) and c:IsAbleToHand()
end
--activation effect processing
```
