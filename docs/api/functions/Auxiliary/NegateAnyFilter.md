# Auxiliary.NegateAnyFilter

## Signature

```lua
Auxiliary.NegateAnyFilter(Card c) -> bool
```

## Description

Filter for effects that negate a face-up card. Trap Monsters only need to be face-up, Spell/Trap Cards must be face-up and not already disabled, and monsters use Auxiliary.NegateMonsterFilter.

## Parameters

- `c` `Card`

## Returns

- `bool` - true if c is a valid card to have its effects negated.

## Source

- [`Utilities/utility.lua:755`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/utility.lua#L755)

## Used By

[Explore 90 Standard card scripts referencing `Auxiliary.NegateAnyFilter`](/tools/script-explorer?format=standard&mode=code&q=Auxiliary.NegateAnyFilter).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [El Shaddoll Apkallone](/examples/cards/50907446) | `50907446` | [Scripts/c50907446.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c50907446.lua) | 3 |
| [Splendor of the Winter Raven Witch](/examples/cards/5837376) | `5837376` | [Scripts/c5837376.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c5837376.lua) | 3 |
| [DoSolfachord Coolia](/examples/cards/80776622) | `80776622` | [Scripts/c80776622.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c80776622.lua) | 3 |
| [Transonic Bird](/examples/cards/34072799) | `34072799` | [Scripts/c34072799.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c34072799.lua) | 3 |
| Sacred Beasts Combined Assault | `50147815` | [Scripts/c50147815.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c50147815.lua) | 2 |
| Power of the Duelist | `71599345` | [Scripts/c71599345.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c71599345.lua) | 3 |
| Astrazma Urania | `18738846` | [Scripts/c18738846.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c18738846.lua) | 4 |
| B.L.A.C.K. Parfait | `65276253` | [Scripts/c65276253.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c65276253.lua) | 2 |
| Elfnotes: Rhapsodia of Madness | `24092792` | [Scripts/c24092792.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c24092792.lua) | 2 |
| Traptrix Atypus | `48183890` | [Scripts/c48183890.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c48183890.lua) | 3 |
| Clown Crew Biancaviso | `82159583` | [Scripts/c82159583.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c82159583.lua) | 4 |
| Radiant Typhoon Mandate | `53813120` | [Scripts/c53813120.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c53813120.lua) | 3 |
| Shadow Severing Strike | `57232301` | [Scripts/c57232301.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c57232301.lua) | 1 |
| Borrelshroud Dragon | `66452432` | [Scripts/c66452432.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c66452432.lua) | 2 |
| Scourge of the White Forest | `93723936` | [Scripts/c93723936.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c93723936.lua) | 1 |
| Angelechy Verdict | `48340269` | [Scripts/c48340269.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c48340269.lua) | 2 |
| Gouki The Master Ogre | `30286474` | [Scripts/c30286474.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c30286474.lua) | 5 |
| Rank-Up-Magic Numeron Force | `48333324` | [Scripts/c48333324.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c48333324.lua) | 1 |
| Icejade Erosion | `53742162` | [Scripts/c53742162.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c53742162.lua) | 2 |
| Ars Magna "Philosophorum" | `90728287` | [Scripts/c90728287.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c90728287.lua) | 2 |
| Dragunity Knight - Areus | `34528176` | [Scripts/c34528176.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c34528176.lua) | 3 |
| The Three Champions of Swordsoul | `74405783` | [Scripts/c74405783.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c74405783.lua) | 3 |
| Kewl Tune RS | `15665977` | [Scripts/c15665977.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c15665977.lua) | 3 |
| Gunkan Suship Uni-class Super-Dreadnought | `94798725` | [Scripts/c94798725.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c94798725.lua) | 3 |

:::

## Script Examples

### El Shaddoll Apkallone (`50907446`)

Source: [Scripts/c50907446.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c50907446.lua)

```lua
end
function c50907446.distg(e,tp,eg,ep,ev,re,r,rp,chk,chkc)
	if chkc then return chkc:IsOnField() and aux.NegateAnyFilter(chkc) end
	if chk==0 then return Duel.IsExistingTarget(aux.NegateAnyFilter,tp,LOCATION_ONFIELD,LOCATION_ONFIELD,1,nil) end
	Duel.Hint(HINT_SELECTMSG,tp,HINTMSG_DISABLE)
```

### Splendor of the Winter Raven Witch (`5837376`)

Source: [Scripts/c5837376.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c5837376.lua)

```lua
end
function s.efftg(e,tp,eg,ep,ev,re,r,rp,chk,chkc)
	if chkc then return chkc:IsOnField() and aux.NegateAnyFilter(chkc) end
	local res1=Duel.GetLocationCount(tp,LOCATION_MZONE)>0
		and Duel.IsExistingMatchingCard(s.spfilter,tp,LOCATION_HAND+LOCATION_GRAVE,0,1,nil,e,tp)
```

### DoSolfachord Coolia (`80776622`)

Source: [Scripts/c80776622.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c80776622.lua)

```lua
end
function c80776622.distg(e,tp,eg,ep,ev,re,r,rp,chk,chkc)
	if chkc then return chkc:IsOnField() and chkc:IsControler(1-tp) and aux.NegateAnyFilter(chkc) end
	if chk==0 then return Duel.IsExistingTarget(aux.NegateAnyFilter,tp,0,LOCATION_ONFIELD,1,nil) end
	local ct=1
```
