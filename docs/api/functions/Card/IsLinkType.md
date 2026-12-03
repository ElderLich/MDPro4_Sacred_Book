# Card.IsLinkType

## Signature

```lua
Card.IsLinkType(Card c, int type) -> bool
```

## Description

Checks whether c's type while used as Link Material contains type.

## Parameters

- `c` `Card`
- `type` `int`

## Returns

- `bool`

## Source

- `D:\Programs\GitHub\ygopro-core\libcard.cpp:3544`

## Guided Examples

Learn how to use this function in context:

- [Link Procedure Guide](/learn/link-procedure)

## Used By

Generated from the local `Scripts/` folder and `cards.cdb`.

- Detected in **142** indexed script(s).
- Search this function in the [Script Explorer](/tools/script-explorer?format=standard&mode=code&q=Card.IsLinkType) with `Card.IsLinkType`.

| Card | ID | Script | Detected Calls |
| --- | ---: | --- | ---: |
| [Levia-Dragoon - Daedalus](/examples/cards/78579058) | `78579058` | [Scripts/c78579058.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c78579058.lua) | 1 |
| [Azure Ocean Dragon Lord - Neo-Daedalus Rage](/examples/cards/41570943) | `41570943` | [Scripts/c41570943.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c41570943.lua) | 1 |
| [Codaedalus](/examples/cards/95627840) | `95627840` | [Scripts/c95627840.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c95627840.lua) | 1 |
| [W:P Fancy Ball](/examples/cards/4993187) | `4993187` | [Scripts/c4993187.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c4993187.lua) | 1 |
| Necromancer of Dragon Magic | `22011594` | [Scripts/c22011594.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c22011594.lua) | 1 |
| Duel Link Dragon, the Duel Dragon | `60025883` | [Scripts/c60025883.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c60025883.lua) | 1 |
| Beyond the Pendulum | `22125101` | [Scripts/c22125101.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c22125101.lua) | 2 |
| Enlilgirsu, the Orcust Mekk-Knight | `74820316` | [Scripts/c74820316.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c74820316.lua) | 1 |
| King of Beasts, Risen from the Valley of Flames | `59128241` | [Scripts/c59128241.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c59128241.lua) | 1 |
| Neo Super Quantal Mech King Blaster Magna | `95493471` | [Scripts/c95493471.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c95493471.lua) | 1 |
| Borrelcode Dragon | `67288539` | [Scripts/c67288539.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c67288539.lua) | 1 |
| Borrelshroud Dragon | `66452432` | [Scripts/c66452432.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c66452432.lua) | 1 |
| Worldsea Dragon Zealantis | `45112597` | [Scripts/c45112597.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c45112597.lua) | 1 |
| Crystron Halqifibrax Prism | `65400671` | [Scripts/c65400671.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c65400671.lua) | 1 |
| Salamangreat Raging Phoenix | `57134592` | [Scripts/c57134592.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c57134592.lua) | 1 |
| Salamangreat Sanctuary | `1295111` | [Scripts/c1295111.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c1295111.lua) | 1 |
| Proxy F Magician | `12450071` | [Scripts/c12450071.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c12450071.lua) | 1 |
| Salamangreat Sunlight Wolf | `87871125` | [Scripts/c87871125.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c87871125.lua) | 1 |
| Rahamu, Envoy of the Sacred Tome | `53904087` | [Scripts/c53904087.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c53904087.lua) | 1 |
| Salamangreat Shrine | `19832229` | [Scripts/c19832229.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c19832229.lua) | 1 |
| S-Force Justify | `35334193` | [Scripts/c35334193.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c35334193.lua) | 1 |
| Code of Soul | `74652966` | [Scripts/c74652966.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c74652966.lua) | 1 |
| Allied Code Talker @Ignister | `39138610` | [Scripts/c39138610.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c39138610.lua) | 1 |
| Accesscode Talker | `86066372` | [Scripts/c86066372.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c86066372.lua) | 1 |
| ...and 118 more |  |  |  |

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
