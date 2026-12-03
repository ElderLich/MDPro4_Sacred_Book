# Card.IsCardType

## Signature

```lua
Card.IsCardType(Card c, int type) -> bool
```

## Description

Returns true if at least one bit in type is present in c:GetCardType(). Use IsAllCardTypes when every requested bit must match.

## Parameters

- `c` `Card`
- `type` `int` - TYPE_* bitmask.

## Returns

- `bool`

## Source

- `D:\Programs\GitHub\ygopro-core\libcard.cpp:3536`

## Guided Examples

Learn how to use this function in context:

- [Applying the October 2026 Engine and Script Changes](/learn/engine-updates)

## Used By

Generated from the local `Scripts/` folder and `cards.cdb`.

- Detected in **9** indexed script(s).
- Search this function in the [Script Explorer](/tools/script-explorer?format=standard&mode=code&q=Card.IsCardType) with `Card.IsCardType`.

| Card | ID | Script | Detected Calls |
| --- | ---: | --- | ---: |
| Angelechy Verdict | `48340269` | [Scripts/c48340269.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c48340269.lua) | 1 |
| Sinful Spoils of the Winter Raven's Forest | `42373771` | [Scripts/c42373771.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c42373771.lua) | 1 |
| Angelechy Strategy Score | `13068112` | [Scripts/c13068112.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c13068112.lua) | 1 |
| Mart, Knight of the Winter Raven | `79980427` | [Scripts/c79980427.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c79980427.lua) | 1 |
| Angelechy Endgame Problem | `12845564` | [Scripts/c12845564.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c12845564.lua) | 1 |
| Aqua Leviathan @Marincess | `93545757` | [Scripts/c93545757.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c93545757.lua) | 1 |
| Purifire of the Winter Raven's Forest | `43596329` | [Scripts/c43596329.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c43596329.lua) | 1 |
| Angelechy Brilliant Move | `59062857` | [Scripts/c59062857.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c59062857.lua) | 1 |
| Deep Forest of the Winter Raven | `19954877` | [Scripts/c19954877.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c19954877.lua) | 1 |

## Script Examples

### Angelechy Verdict (`48340269`)

Source: [Scripts/c48340269.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c48340269.lua)

```lua
end
function s.tefilter(c)
	return c:IsSetCard(0x1e2) and c:IsCardType(TYPE_MONSTER) and c:IsFaceup()
end
function s.target(e,tp,eg,ep,ev,re,r,rp,chk,chkc)
```

### Sinful Spoils of the Winter Raven's Forest (`42373771`)

Source: [Scripts/c42373771.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c42373771.lua)

```lua
function s.spfilter(c,tp)
	return c:IsFaceup()
		and c:IsCardType(TYPE_MONSTER)
		and c:IsAbleToDeckAsCost() and Duel.GetMZoneCount(tp,c)>0
		and (c:IsType(TYPE_MONSTER) and c:IsLevel(1) and c:IsAttribute(ATTRIBUTE_FIRE)
```

### Angelechy Strategy Score (`13068112`)

Source: [Scripts/c13068112.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c13068112.lua)

```lua
end
function s.tefilter(c,tp)
	return c:IsSetCard(0x1e2) and c:IsCardType(TYPE_MONSTER)
		and c:IsAbleToExtra() and c:IsFaceup() and c:GetOwner()==tp
end
```
