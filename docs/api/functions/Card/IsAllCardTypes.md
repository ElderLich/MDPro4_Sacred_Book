# Card.IsAllCardTypes

## Signature

```lua
Card.IsAllCardTypes(Card c, int type) -> bool
```

## Description

Returns true if every bit in type is present in c:GetCardType(). A zero mask matches.

## Parameters

- `c` `Card`
- `type` `int` - TYPE_* bitmask.

## Returns

- `bool`

## Source

- [`libcard.cpp:3537`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3537)
- [`Define/def.lua:663`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L663)

## Guided Examples

Learn how to use this function in context:

- [Applying the October 2026 Engine and Script Changes](/learn/engine-updates)

## Used By

[Explore 14 Standard card scripts referencing `Card.IsAllCardTypes`](/tools/script-explorer?format=standard&mode=code&q=Card.IsAllCardTypes).

::: details Browse 14 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Pere-Zenet Em Heru](/examples/cards/46273941) | `46273941` | [Scripts/c46273941.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c46273941.lua) | 1 |
| [Amduat Zenet](/examples/cards/45151304) | `45151304` | [Scripts/c45151304.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c45151304.lua) | 2 |
| Zenet Revelator Nefertari | `84512726` | [Scripts/c84512726.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c84512726.lua) | 1 |
| Tau-Zenet Adjat | `73490148` | [Scripts/c73490148.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c73490148.lua) | 1 |
| Marincess Truth Heart | `66338401` | [Scripts/c66338401.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c66338401.lua) | 1 |
| Zenet-Nakhte Sphinx | `47095439` | [Scripts/c47095439.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c47095439.lua) | 1 |
| Marincess Overflow | `29711214` | [Scripts/c29711214.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c29711214.lua) | 1 |
| Return Journey to the Light "Zenet" | `9762295` | [Scripts/c9762295.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c9762295.lua) | 1 |
| Zenet Revelator Amenhotep | `10007434` | [Scripts/c10007434.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c10007434.lua) | 1 |
| Zenet-Mose Nekhbet | `10884847` | [Scripts/c10884847.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c10884847.lua) | 1 |
| Zenet Cataract | `12555008` | [Scripts/c12555008.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c12555008.lua) | 1 |
| Marincess Ulpis | `67050049` | [Scripts/c67050049.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c67050049.lua) | 1 |
| Zenet Thunder Fall | `48940617` | [Scripts/c48940617.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c48940617.lua) | 1 |
| Ancient Secrets | `30752324` | [Scripts/c30752324.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c30752324.lua) | 1 |

:::

## Script Examples

### Pere-Zenet Em Heru (`46273941`)

Source: [Scripts/c46273941.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c46273941.lua)

```lua
end
function s.matfilter(c,e)
	return c:IsAllCardTypes(TYPE_NORMAL+TYPE_MONSTER)
		and c:IsFaceupEx() and c:IsAbleToGrave() and not c:IsImmuneToEffect(e)
end
```

### Amduat Zenet (`45151304`)

Source: [Scripts/c45151304.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c45151304.lua)

```lua
end
function s.matfilter(c)
	return c:IsAllCardTypes(TYPE_NORMAL+TYPE_MONSTER)
		and c:IsFaceupEx() and c:IsAbleToGrave()
end
```

### Zenet Revelator Nefertari (`84512726`)

Source: [Scripts/c84512726.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c84512726.lua)

```lua
end
function s.chkfilter(c)
	return c:IsFaceupEx() and c:IsAllCardTypes(TYPE_NORMAL+TYPE_MONSTER)
end
function s.setfilter(c)
```
