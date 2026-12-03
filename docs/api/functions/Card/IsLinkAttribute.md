# Card.IsLinkAttribute

## Signature

```lua
Card.IsLinkAttribute(Card c, int attribute, [int player]) -> bool
```

## Description

Checks whether c's Attribute while used as Link Material contains attribute.
player defaults to the current reason player. The core uses c:GetLinkAttribute(player), so Link Material Attribute-changing effects are included.

## Parameters

- `c` `Card`
- `attribute` `int`
- `player` `int` optional - default: current reason player

## Returns

- `bool`

## Source

- [`libcard.cpp:3554`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3554)
- [`Define/def.lua:760`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L760)

## Guided Examples

Learn how to use this function in context:

- [Link Procedure Guide](/learn/link-procedure)

## Used By

[Explore 60 Standard card scripts referencing `Card.IsLinkAttribute`](/tools/script-explorer?format=standard&mode=code&q=Card.IsLinkAttribute).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Levia-Dragoon - Daedalus](/examples/cards/78579058) | `78579058` | [Scripts/c78579058.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c78579058.lua) | 1 |
| [Codaedalus](/examples/cards/95627840) | `95627840` | [Scripts/c95627840.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c95627840.lua) | 1 |
| [Fiendsmith's Sequence](/examples/cards/49867899) | `49867899` | [Scripts/c49867899.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c49867899.lua) | 1 |
| [Yummy★Snatchy](/examples/cards/30581601) | `30581601` | [Scripts/c30581601.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c30581601.lua) | 1 |
| King of Beasts, Risen from the Valley of Flames | `59128241` | [Scripts/c59128241.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c59128241.lua) | 1 |
| Salamangreat Raging Phoenix | `57134592` | [Scripts/c57134592.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c57134592.lua) | 1 |
| Laevateinn the Burning Blade | `6260560` | [Scripts/c6260560.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c6260560.lua) | 1 |
| Archidux, the Squid Sorcerer | `24902348` | [Scripts/c24902348.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c24902348.lua) | 1 |
| Fiendsmith's Requiem | `2463794` | [Scripts/c2463794.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c2463794.lua) | 1 |
| Harpie Conductor | `85696777` | [Scripts/c85696777.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c85696777.lua) | 1 |
| Salamangreat Sunlight Wolf | `87871125` | [Scripts/c87871125.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c87871125.lua) | 1 |
| Salamangreat Pyro Phoenix | `31313405` | [Scripts/c31313405.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c31313405.lua) | 1 |
| Hi-Speedroid Rubber Band Shooter | `72813401` | [Scripts/c72813401.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c72813401.lua) | 1 |
| Marincess Wonder Heart | `94207108` | [Scripts/c94207108.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c94207108.lua) | 1 |
| Breachborrel Dragon | `90011273` | [Scripts/c90011273.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c90011273.lua) | 1 |
| Miasma Necromancer | `69176851` | [Scripts/c69176851.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c69176851.lua) | 1 |
| Marincess Aqua Argonaut | `20934852` | [Scripts/c20934852.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c20934852.lua) | 1 |
| Galaxy-Eyes Solflare Dragon | `3356494` | [Scripts/c3356494.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c3356494.lua) | 1 |
| Marincess Great Bubble Reef | `47910940` | [Scripts/c47910940.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c47910940.lua) | 1 |
| Ukanomitsune-no-Onari | `49451215` | [Scripts/c49451215.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c49451215.lua) | 1 |
| Ancient Warriors Oath - Double Dragon Lords | `65711558` | [Scripts/c65711558.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c65711558.lua) | 1 |
| Fiendsmith's Agnumday | `32991300` | [Scripts/c32991300.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c32991300.lua) | 1 |
| Trisborrel Dragon | `3957130` | [Scripts/c3957130.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c3957130.lua) | 1 |
| Salamangreat Heatleo | `41463181` | [Scripts/c41463181.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c41463181.lua) | 1 |

:::

## Script Examples

### Levia-Dragoon - Daedalus (`78579058`)

Source: [Scripts/c78579058.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c78579058.lua)

```lua
end
function s.mfilter(c)
	return c:IsLinkAttribute(ATTRIBUTE_WATER)
end
function s.glcheck(g,c,tp)
```

### Codaedalus (`95627840`)

Source: [Scripts/c95627840.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c95627840.lua)

```lua
end
function s.mfilter(c)
	return c:IsLinkAttribute(ATTRIBUTE_WATER)
end
function s.glcheck(g,c,tp)
```

### Fiendsmith's Sequence (`49867899`)

Source: [Scripts/c49867899.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c49867899.lua)

```lua
end
function s.mfilter(c)
	return c:IsLinkRace(RACE_FIEND) and c:IsLinkAttribute(ATTRIBUTE_LIGHT)
end
function s.filter0(c)
```
