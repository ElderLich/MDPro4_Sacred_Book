# Card.GetRitualLevel

## Signature

```lua
Card.GetRitualLevel(Card c, Card rc) -> int
```

## Description

Returns the Ritual Level value c contributes for Ritual Monster rc.

## Parameters

- `c` `Card`
- `rc` `Card`

## Returns

- `int`

## Source

- [`libcard.cpp:3463`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3463)
- [`Define/def.lua:224`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L224)

## Guided Examples

Learn how to use this function in context:

- [Ritual Procedure Guide](/learn/ritual-procedure)

## Used By

[Explore 10 Standard card scripts referencing `Card.GetRitualLevel`](/tools/script-explorer?format=standard&mode=code&q=Card.GetRitualLevel).

::: details Browse 10 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Pere-Zenet Em Heru](/examples/cards/46273941) | `46273941` | [Scripts/c46273941.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c46273941.lua) | 1 |
| [Amduat Zenet](/examples/cards/45151304) | `45151304` | [Scripts/c45151304.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c45151304.lua) | 1 |
| [Nekroz Kaleidoscope](/examples/cards/51124303) | `51124303` | [Scripts/c51124303.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c51124303.lua) | 1 |
| Reinzwurm Conquest | `84788710` | [Scripts/c84788710.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c84788710.lua) | 2 |
| Drytron Meteonis Draconids | `69815951` | [Scripts/c69815951.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c69815951.lua) | 2 |
| Drytron Meteonis Quadrantids | `95209656` | [Scripts/c95209656.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c95209656.lua) | 2 |
| Vendread Reunion | `2266498` | [Scripts/c2266498.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c2266498.lua) | 1 |
| Luminous Dragon Ritual | `34834619` | [Scripts/c34834619.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c34834619.lua) | 2 |
| Advanced Ritual Art | `46052429` | [Scripts/c46052429.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c46052429.lua) | 2 |
| Emperor Tanuki's Critter Count | `20560620` | [Scripts/c20560620.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c20560620.lua) | 2 |

:::

## Script Examples

### Pere-Zenet Em Heru (`46273941`)

Source: [Scripts/c46273941.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c46273941.lua)

```lua
function s.getrlv(c,rc)
	if c:IsType(TYPE_MONSTER) then
		return c:GetRitualLevel(rc)
	else
		return c:GetOriginalLevel()
```

### Amduat Zenet (`45151304`)

Source: [Scripts/c45151304.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c45151304.lua)

```lua
function s.getrlv(c,rc)
	if c:IsType(TYPE_MONSTER) then
		return c:GetRitualLevel(rc)
	else
		return c:GetOriginalLevel()
```

### Nekroz Kaleidoscope (`51124303`)

Source: [Scripts/c51124303.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c51124303.lua)

```lua
end
function c51124303.rfilter(c,mc)
	local mlv=mc:GetRitualLevel(c)
	if mlv==mc:GetLevel() then return false end
	local lv=c:GetLevel()
```
