# Card.GetLink

## Signature

```lua
Card.GetLink(Card c) -> int
```

## Description

Returns c's Link Rating, or 0 if c is not a Link Monster.

## Parameters

- `c` `Card`

## Returns

- `int`

## Source

- [`libcard.cpp:3461`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3461)
- [`Define/def.lua:210`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L210)

## Guided Examples

Learn how to use this function in context:

- [Link Procedure Guide](/learn/link-procedure)

## Used By

[Explore 60 Standard card scripts referencing `Card.GetLink`](/tools/script-explorer?format=standard&mode=code&q=Card.GetLink).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Levia-Dragoon - Daedalus](/examples/cards/78579058) | `78579058` | [Scripts/c78579058.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c78579058.lua) | 3 |
| [Azure Ocean Dragon Lord - Neo-Daedalus Rage](/examples/cards/41570943) | `41570943` | [Scripts/c41570943.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c41570943.lua) | 3 |
| [Codaedalus](/examples/cards/95627840) | `95627840` | [Scripts/c95627840.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c95627840.lua) | 3 |
| Archidux, the Squid Sorcerer | `24902348` | [Scripts/c24902348.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c24902348.lua) | 2 |
| Marincess Cascade | `27012990` | [Scripts/c27012990.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c27012990.lua) | 1 |
| Marincess Truth Heart | `66338401` | [Scripts/c66338401.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c66338401.lua) | 2 |
| Clown Crew Finale | `84031736` | [Scripts/c84031736.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c84031736.lua) | 2 |
| Accesscode Talker | `86066372` | [Scripts/c86066372.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c86066372.lua) | 1 |
| Tri-Brigade Nervall | `14816857` | [Scripts/c14816857.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c14816857.lua) | 1 |
| Marincess Coral Triangle | `84546257` | [Scripts/c84546257.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c84546257.lua) | 2 |
| Tri-Brigade Fraktall | `87209160` | [Scripts/c87209160.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c87209160.lua) | 1 |
| Tri-Brigade Hammer | `92269002` | [Scripts/c92269002.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c92269002.lua) | 1 |
| Tri-Brigade Kitt | `56196385` | [Scripts/c56196385.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c56196385.lua) | 1 |
| Tri-Brigade Kerass | `50810455` | [Scripts/c50810455.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c50810455.lua) | 1 |
| Sharv Sarga | `75728539` | [Scripts/c75728539.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c75728539.lua) | 1 |
| Gergonne's End | `59490397` | [Scripts/c59490397.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c59490397.lua) | 1 |
| Benghalancer the Resurgent | `73345237` | [Scripts/c73345237.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c73345237.lua) | 2 |
| Quadborrel Dragon | `29296344` | [Scripts/c29296344.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c29296344.lua) | 1 |
| Fiendsmith's Desirae | `82135803` | [Scripts/c82135803.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c82135803.lua) | 2 |
| V-LAN Hydra | `13536606` | [Scripts/c13536606.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c13536606.lua) | 2 |
| Rustin Mammoth | `3434362` | [Scripts/c3434362.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c3434362.lua) | 2 |
| Cyberse Clock Dragon | `42717221` | [Scripts/c42717221.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c42717221.lua) | 1 |
| Akashic Magician | `28776350` | [Scripts/c28776350.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c28776350.lua) | 2 |
| Sunvine Thrasher | `91557476` | [Scripts/c91557476.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c91557476.lua) | 2 |

:::

## Script Examples

### Levia-Dragoon - Daedalus (`78579058`)

Source: [Scripts/c78579058.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c78579058.lua)

```lua
end
function s.GetLinkCount(c)
	if c:IsLinkType(TYPE_LINK) and c:GetLink()>1 then
		return 1+0x10000*c:GetLink()
	else return 1 end
```

### Azure Ocean Dragon Lord - Neo-Daedalus Rage (`41570943`)

Source: [Scripts/c41570943.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c41570943.lua)

```lua
end
function s.GetLinkCount(c)
	if c:IsLinkType(TYPE_LINK) and c:GetLink()>1 then
		return 1+0x10000*c:GetLink()
	else return 1 end
```

### Codaedalus (`95627840`)

Source: [Scripts/c95627840.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c95627840.lua)

```lua
end
function s.GetLinkCount(c)
	if c:IsLinkType(TYPE_LINK) and c:GetLink()>1 then
		return 1+0x10000*c:GetLink()
	else return 1 end
```
