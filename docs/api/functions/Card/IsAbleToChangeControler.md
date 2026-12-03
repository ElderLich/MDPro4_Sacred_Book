# Card.IsAbleToChangeControler

## Signature

```lua
Card.IsAbleToChangeControler(Card c) -> bool
```

## Description

Checks only whether c is free of EFFECT_CANNOT_CHANGE_CONTROL.

## Parameters

- `c` `Card`

## Returns

- `bool`

## Source

- [`libcard.cpp:3684`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3684)
- [`Define/def.lua:1582`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1582)

## Guided Examples

Learn how to use this function in context:

- [Control Change](/learn/control-change)

## Used By

[Explore 89 Standard card scripts referencing `Card.IsAbleToChangeControler`](/tools/script-explorer?format=standard&mode=code&q=Card.IsAbleToChangeControler).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Radiant Typhoon Varuroon, the Marine Eidolon](/examples/cards/39341885) | `39341885` | [Scripts/c39341885.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c39341885.lua) | 2 |
| [D/D/D/D Super-Dimensional Sovereign Emperor Zero Paradox](/examples/cards/97417863) | `97417863` | [Scripts/c97417863.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c97417863.lua) | 3 |
| Zoroa, the Magistus Verethragna | `37260677` | [Scripts/c37260677.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c37260677.lua) | 1 |
| Relinquished Fusion | `78063197` | [Scripts/c78063197.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c78063197.lua) | 1 |
| Meklord Astro Mekanikle | `63468625` | [Scripts/c63468625.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c63468625.lua) | 1 |
| Yummy★Redemption | `65853758` | [Scripts/c65853758.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c65853758.lua) | 2 |
| Cyberdark End Dragon | `37542782` | [Scripts/c37542782.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c37542782.lua) | 1 |
| Snake-Eyes Vengeance Dragon | `79415624` | [Scripts/c79415624.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c79415624.lua) | 1 |
| Relinquished the Wicked Eye of Illusion | `63250533` | [Scripts/c63250533.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c63250533.lua) | 1 |
| Courageous Crimson Chevalier Bradamante | `91479482` | [Scripts/c91479482.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c91479482.lua) | 1 |
| Allure Queen LV5 | `23756165` | [Scripts/c23756165.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c23756165.lua) | 1 |
| Immortal Phoenix Gearfried | `22091647` | [Scripts/c22091647.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c22091647.lua) | 1 |
| Draco Awakening | `66092596` | [Scripts/c66092596.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c66092596.lua) | 1 |
| Mikanko Spiritwalk | `53174748` | [Scripts/c53174748.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c53174748.lua) | 1 |
| Snake-Eyes Doomed Dragon | `58071334` | [Scripts/c58071334.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c58071334.lua) | 1 |
| Millennium-Eyes Restrict | `41578483` | [Scripts/c41578483.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c41578483.lua) | 1 |
| Meklord Emperor Granel | `4545683` | [Scripts/c4545683.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c4545683.lua) | 1 |
| Majestic Absorption | `63144961` | [Scripts/c63144961.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c63144961.lua) | 1 |
| Meklord Emperor Skiel | `31930787` | [Scripts/c31930787.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c31930787.lua) | 1 |
| Nightmare-Eyes Restrict | `30138615` | [Scripts/c30138615.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c30138615.lua) | 1 |
| Sky Striker Ace - Azalea Temperance | `56741506` | [Scripts/c56741506.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c56741506.lua) | 1 |
| Altergeist Adminia | `61470213` | [Scripts/c61470213.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c61470213.lua) | 1 |
| Underground Arachnid | `63465535` | [Scripts/c63465535.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c63465535.lua) | 1 |
| Meklord Emperor Wisel | `68140974` | [Scripts/c68140974.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c68140974.lua) | 1 |

:::

## Script Examples

### Radiant Typhoon Varuroon, the Marine Eidolon (`39341885`)

Source: [Scripts/c39341885.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c39341885.lua)

```lua
end
function s.mvfilter(c)
	return c:IsFaceup() and (c:IsControler(c:GetOwner()) or c:IsAbleToChangeControler())
		and not c:IsForbidden() and c:CheckUniqueOnField(c:GetOwner())
end
```

### D/D/D/D Super-Dimensional Sovereign Emperor Zero Paradox (`97417863`)

Source: [Scripts/c97417863.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c97417863.lua)

```lua
end
function c97417863.pltg(e,tp,eg,ep,ev,re,r,rp,chk,chkc)
	if chkc then return chkc:IsLocation(LOCATION_PZONE) and chkc:IsControler(1-tp) and chkc:IsAbleToChangeControler() end
	local c=e:GetHandler()
	if chk==0 then return Duel.IsExistingTarget(Card.IsAbleToChangeControler,tp,0,LOCATION_PZONE,1,nil)
```

### Zoroa, the Magistus Verethragna (`37260677`)

Source: [Scripts/c37260677.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c37260677.lua)

```lua
	return c:IsFaceupEx() and c:IsAllTypes(TYPE_EFFECT+TYPE_MONSTER) and not c:IsForbidden() and c:CheckUniqueOnField(tp)
		and (c:IsLocation(LOCATION_GRAVE) and c:IsControler(tp)
		or c:IsLocation(LOCATION_MZONE) and c:IsControler(1-tp) and c:IsAbleToChangeControler())
end
function s.eqtg(e,tp,eg,ep,ev,re,r,rp,chk,chkc)
```
