# Card.IsLinkSetCard

## Signature

```lua
Card.IsLinkSetCard(Card c, int setcode1, [int setcode2], [... int]) -> bool
```

## Description

Checks whether c can be treated as any supplied setcode while used as Link Material. Nil setcode arguments are skipped.

## Parameters

- `c` `Card`
- `setcode1` `int`
- `setcode2` `int` optional
- `...` `int` optional

## Returns

- `bool`

## Source

- [`libcard.cpp:3450`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3450)
- [`Define/def.lua:165`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L165)

## Guided Examples

Learn how to use this function in context:

- [Archetypes and Set Codes](/learn/archetypes-and-setcodes)

## Used By

[Explore 137 Standard card scripts referencing `Card.IsLinkSetCard`](/tools/script-explorer?format=standard&mode=code&q=Card.IsLinkSetCard).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Radiant Typhoon Varuroon, the Marine Eidolon](/examples/cards/39341885) | `39341885` | [Scripts/c39341885.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c39341885.lua) | 1 |
| Gouki Sheik Ogre | `7382007` | [Scripts/c7382007.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c7382007.lua) | 1 |
| The Weather Painter Moonbow | `95515518` | [Scripts/c95515518.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c95515518.lua) | 1 |
| Gem-Knight Phantom Quartz | `24484270` | [Scripts/c24484270.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c24484270.lua) | 1 |
| Enlilgirsu, the Orcust Mekk-Knight | `74820316` | [Scripts/c74820316.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c74820316.lua) | 1 |
| Prank-Kids Bow-Wow-Bark | `43886072` | [Scripts/c43886072.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c43886072.lua) | 1 |
| R.B. Shepherd's Crook | `80071619` | [Scripts/c80071619.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c80071619.lua) | 1 |
| Ars Magna Elfnote | `23133136` | [Scripts/c23133136.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c23133136.lua) | 1 |
| Unchained Firelord of Yama | `94014327` | [Scripts/c94014327.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c94014327.lua) | 1 |
| Prank-Kids Dodo-Doodle-Doo | `17382973` | [Scripts/c17382973.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c17382973.lua) | 1 |
| Neo Super Quantal Mech King Blaster Magna | `95493471` | [Scripts/c95493471.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c95493471.lua) | 1 |
| Altergeist Memorygant | `23790299` | [Scripts/c23790299.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c23790299.lua) | 1 |
| Sky Striker Ace = Zero | `76072561` | [Scripts/c76072561.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c76072561.lua) | 1 |
| S-Force Justify | `35334193` | [Scripts/c35334193.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c35334193.lua) | 1 |
| Marincess Truth Heart | `66338401` | [Scripts/c66338401.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c66338401.lua) | 1 |
| Gouki The Master Ogre | `30286474` | [Scripts/c30286474.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c30286474.lua) | 1 |
| Overburst Dragon | `15627227` | [Scripts/c15627227.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c15627227.lua) | 1 |
| D/D/D Abyss King Gilgamesh | `9024198` | [Scripts/c9024198.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c9024198.lua) | 1 |
| Ritual Beast Ulti-Kimunfalcos | `58811192` | [Scripts/c58811192.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c58811192.lua) | 1 |
| Wind-Up Zenmaintenance | `1735088` | [Scripts/c1735088.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c1735088.lua) | 1 |
| Ars Magna DoomZ | `96749437` | [Scripts/c96749437.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c96749437.lua) | 1 |
| X-Krawler Qualiark | `92781606` | [Scripts/c92781606.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c92781606.lua) | 1 |
| Tri-Brigade Bearbrumm the Rampant Rampager | `47163170` | [Scripts/c47163170.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c47163170.lua) | 1 |
| Marincess Coral Triangle | `84546257` | [Scripts/c84546257.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c84546257.lua) | 1 |

:::

## Script Examples

### Radiant Typhoon Varuroon, the Marine Eidolon (`39341885`)

Source: [Scripts/c39341885.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c39341885.lua)

```lua
function s.initial_effect(c)
	aux.AddCodeList(c,5318639)
	aux.AddLinkProcedure(c,aux.FilterBoolFunction(Card.IsLinkSetCard,0x1d1),2,2)
	c:EnableReviveLimit()
	--to hand
```

### Gouki Sheik Ogre (`7382007`)

Source: [Scripts/c7382007.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c7382007.lua)

```lua
	--link summon
	c:EnableReviveLimit()
	aux.AddLinkProcedure(c,aux.FilterBoolFunction(Card.IsLinkSetCard,0xfc),2,2)
	--special summon
	local e1=Effect.CreateEffect(c)
```

### The Weather Painter Moonbow (`95515518`)

Source: [Scripts/c95515518.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c95515518.lua)

```lua
	--link summon
	c:EnableReviveLimit()
	aux.AddLinkProcedure(c,aux.FilterBoolFunction(Card.IsLinkSetCard,0x109),3,3)
	--spsummon
	local e1=Effect.CreateEffect(c)
```
