# Card.IsControlerCanBeChanged

## Signature

```lua
Card.IsControlerCanBeChanged(Card c, [bool ignore_mzone], [int zone]) -> bool
```

## Description

Checks whether control of c can currently move to the other player.
The card must be in the Monster Zone and must not be affected by EFFECT_CANNOT_CHANGE_CONTROL. Unless ignore_mzone is true, the opponent must also have an available Monster Zone in zone.

## Parameters

- `c` `Card`
- `ignore_mzone` `bool` optional - default: false
- `zone` `int` optional - default: 0xff

## Returns

- `bool`

## Source

- [`libcard.cpp:3685`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3685)
- [`Define/def.lua:1590`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1590)

## Guided Examples

Learn how to use this function in context:

- [Control Change](/learn/control-change)

## Used By

[Explore 131 Standard card scripts referencing `Card.IsControlerCanBeChanged`](/tools/script-explorer?format=standard&mode=code&q=Card.IsControlerCanBeChanged).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Goyo Emperor](/examples/cards/59255742) | `59255742` | [Scripts/c59255742.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c59255742.lua) | 1 |
| [Tellusion the Magna Warrior](/examples/cards/24431911) | `24431911` | [Scripts/c24431911.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c24431911.lua) | 1 |
| Enlilgirsu, the Orcust Mekk-Knight | `74820316` | [Scripts/c74820316.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c74820316.lua) | 1 |
| R.B. Lambda Blade | `17188206` | [Scripts/c17188206.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c17188206.lua) | 3 |
| Phara the Primordial Goddess | `82344137` | [Scripts/c82344137.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c82344137.lua) | 1 |
| Possessed Destiny - Wynn | `60516416` | [Scripts/c60516416.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c60516416.lua) | 1 |
| Eternal Bond | `45283341` | [Scripts/c45283341.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c45283341.lua) | 1 |
| Fabled Levilazebul | `21281085` | [Scripts/c21281085.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c21281085.lua) | 1 |
| Primite Howl | `41488249` | [Scripts/c41488249.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c41488249.lua) | 1 |
| Vanquish Soul Hollie Sue | `93156774` | [Scripts/c93156774.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c93156774.lua) | 2 |
| Borreload Dragon | `31833038` | [Scripts/c31833038.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c31833038.lua) | 1 |
| Sun God Domination | `43266500` | [Scripts/c43266500.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c43266500.lua) | 1 |
| Hecahands Xeno | `94410955` | [Scripts/c94410955.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c94410955.lua) | 3 |
| Dark Lord Zorc | `73320394` | [Scripts/c73320394.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c73320394.lua) | 2 |
| Distrust Paranoia | `81965543` | [Scripts/c81965543.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c81965543.lua) | 4 |
| Chaotic Elements | `92221402` | [Scripts/c92221402.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c92221402.lua) | 3 |
| Number S38: Titanic Galaxy | `16110708` | [Scripts/c16110708.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c16110708.lua) | 1 |
| Ancient Warriors Saga - Deception and Betrayal | `45115956` | [Scripts/c45115956.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c45115956.lua) | 1 |
| Predaplant Longinephila | `44994712` | [Scripts/c44994712.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c44994712.lua) | 1 |
| Borreload Liberator Dragon | `27096833` | [Scripts/c27096833.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c27096833.lua) | 1 |
| Amaze Attraction Viking Vortex | `97182396` | [Scripts/c97182396.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c97182396.lua) | 1 |
| SPYRAL MISSION - Recapture | `39373426` | [Scripts/c39373426.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c39373426.lua) | 6 |
| Harpie &amp; Amazoness Rakshasa Formation | `57283005` | [Scripts/c57283005.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c57283005.lua) | 1 |
| Tragoedia | `98777036` | [Scripts/c98777036.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c98777036.lua) | 1 |

:::

## Script Examples

### Goyo Emperor (`59255742`)

Source: [Scripts/c59255742.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c59255742.lua)

```lua
end
function c59255742.filter(c,tp)
	return c:IsSummonPlayer(1-tp) and c:IsControlerCanBeChanged(true)
end
function c59255742.target(e,tp,eg,ep,ev,re,r,rp,chk)
```

### Tellusion the Magna Warrior (`24431911`)

Source: [Scripts/c24431911.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c24431911.lua)

```lua
	local tc=Duel.GetFirstTarget()
	if tc:IsRelateToChain() and tc:IsLocation(LOCATION_MZONE) then
		if e:GetLabel()==1 and tc:IsControlerCanBeChanged()
			and Duel.SelectYesNo(tp,aux.Stringid(id,3)) then
			Duel.GetControl(tc,tp)
```

### Enlilgirsu, the Orcust Mekk-Knight (`74820316`)

Source: [Scripts/c74820316.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c74820316.lua)

```lua
end
function s.gcfilter2(c)
	return c:IsFaceup() and c:IsControlerCanBeChanged()
end
function s.thtg(e,tp,eg,ep,ev,re,r,rp,chk,chkc)
```
