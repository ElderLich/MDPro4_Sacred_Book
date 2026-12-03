# Auxiliary.IsMaterialListCode

## Signature

```lua
Auxiliary.IsMaterialListCode(Card c, int code) -> bool|nil
```

## Description

Checks whether code is present in c.material, normally populated by AddMaterialCodeList; returns true or nil.

## Parameters

- `c` `Card`
- `code` `int`

## Returns

- `bool|nil`

## Source

- [`Utilities/utility.lua:512`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/utility.lua#L512)

## Used By

[Explore 44 Standard card scripts referencing `Auxiliary.IsMaterialListCode`](/tools/script-explorer?format=standard&mode=code&q=Auxiliary.IsMaterialListCode).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [The Gaze of Timaeus](/examples/cards/22283204) | `22283204` | [Scripts/c22283204.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c22283204.lua) | 1 |
| XYZ-Hyper Dragon Cannon | `75748977` | [Scripts/c75748977.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c75748977.lua) | 1 |
| Ojamassimilation | `2390019` | [Scripts/c2390019.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c2390019.lua) | 1 |
| Overload Future Fusion | `33099732` | [Scripts/c33099732.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c33099732.lua) | 1 |
| Alba System Dogmatikalamity | `93053159` | [Scripts/c93053159.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c93053159.lua) | 1 |
| Ultimate Fusion | `71143015` | [Scripts/c71143015.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c71143015.lua) | 4 |
| Contact Gate | `41933425` | [Scripts/c41933425.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c41933425.lua) | 1 |
| Branded Fusion | `44362883` | [Scripts/c44362883.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c44362883.lua) | 1 |
| Mirrorjade the Iceblade Dragon | `44146295` | [Scripts/c44146295.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c44146295.lua) | 1 |
| Fusion Draft | `55158350` | [Scripts/c55158350.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c55158350.lua) | 1 |
| Branded Retribution | `17751597` | [Scripts/c17751597.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c17751597.lua) | 2 |
| Destruction Swordsman Fusion | `41940225` | [Scripts/c41940225.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c41940225.lua) | 1 |
| Neos Fusion | `14088859` | [Scripts/c14088859.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c14088859.lua) | 4 |
| Keeper of Dragon Magic | `48048590` | [Scripts/c48048590.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c48048590.lua) | 1 |
| Branded Expulsion | `1041278` | [Scripts/c1041278.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c1041278.lua) | 2 |
| Springans Merrymaker | `48285768` | [Scripts/c48285768.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c48285768.lua) | 1 |
| Xtra HERO Infernal Devicer | `19324993` | [Scripts/c19324993.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c19324993.lua) | 1 |
| Springans Call! | `83199011` | [Scripts/c83199011.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c83199011.lua) | 1 |
| The Golden Swordsoul | `82489470` | [Scripts/c82489470.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c82489470.lua) | 1 |
| XYZ Hyper Cannon | `21723081` | [Scripts/c21723081.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c21723081.lua) | 1 |
| Brightest, Blazing, Branded King | `19271881` | [Scripts/c19271881.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c19271881.lua) | 1 |
| Decisive Battle of Golgonda | `70485614` | [Scripts/c70485614.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c70485614.lua) | 1 |
| Springans Kitt | `45484331` | [Scripts/c45484331.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c45484331.lua) | 1 |
| The Eye of Timaeus | `1784686` | [Scripts/c1784686.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c1784686.lua) | 1 |

:::

## Script Examples

### The Gaze of Timaeus (`22283204`)

Source: [Scripts/c22283204.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c22283204.lua)

```lua
end
function s.fusfilter(c,e,tp,code,mc)
	return c:IsType(TYPE_FUSION) and aux.IsMaterialListCode(c,code)
		and Duel.GetLocationCountFromEx(tp,tp,mc,c)>0 and c:IsCanBeSpecialSummoned(e,SUMMON_TYPE_FUSION,tp,false,false)
end
```

### XYZ-Hyper Dragon Cannon (`75748977`)

Source: [Scripts/c75748977.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c75748977.lua)

```lua
end
function s.spfilter(c,e,tp,fc)
	return c:IsFaceupEx() and aux.IsMaterialListCode(fc,c:GetCode()) and c:IsCanBeSpecialSummoned(e,0,tp,false,false)
end
function s.fselect(tg,tp,ec)
```

### Ojamassimilation (`2390019`)

Source: [Scripts/c2390019.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c2390019.lua)

```lua
end
function c2390019.spfilter(c,e,tp,fc)
	return aux.IsMaterialListCode(fc,c:GetCode()) and c:IsCanBeSpecialSummoned(e,0,tp,false,false)
end
function c2390019.fselect(cg,tp,tg)
```
