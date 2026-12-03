# Card.GetLinkAttribute

## Signature

```lua
Card.GetLinkAttribute(Card c, [int player]) -> int
```

## Description

Returns the Attribute c uses as Link Material for player, defaulting to the current reason player.

## Parameters

- `c` `Card`
- `player` `int` optional - default: current reason player

## Returns

- `int`

## Source

- [`libcard.cpp:3488`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3488)
- [`Define/def.lua:367`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L367)

## Used By

[Explore 10 Standard card scripts referencing `Card.GetLinkAttribute`](/tools/script-explorer?format=standard&mode=code&q=Card.GetLinkAttribute).

::: details Browse 10 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| ASHLAN U1000 | `44376395` | [Scripts/c44376395.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c44376395.lua) | 1 |
| Decode Talker Heatsoul | `61245672` | [Scripts/c61245672.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c61245672.lua) | 1 |
| Union Carrier | `83152482` | [Scripts/c83152482.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c83152482.lua) | 2 |
| Curious, the Lightsworn Dominion | `98095162` | [Scripts/c98095162.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c98095162.lua) | 1 |
| Herald of Mirage Lights | `46935289` | [Scripts/c46935289.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c46935289.lua) | 1 |
| Five-Headed Link Dragon | `10669138` | [Scripts/c10669138.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c10669138.lua) | 1 |
| Darkness Metal, the Dragon of Dark Steel | `79266769` | [Scripts/c79266769.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c79266769.lua) | 1 |
| Ib the World Chalice Priestess | `77610772` | [Scripts/c77610772.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c77610772.lua) | 1 |
| The Arrival Cyberse @Ignister | `11738489` | [Scripts/c11738489.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c11738489.lua) | 1 |
| Aleister the Invoker of Madness | `97973962` | [Scripts/c97973962.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c97973962.lua) | 1 |

:::

## Script Examples

### ASHLAN U1000 (`44376395`)

Source: [Scripts/c44376395.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c44376395.lua)

```lua
end
function s.lcheck(g)
	return not aux.SameValueCheck(g,Card.GetLinkRace) and not aux.SameValueCheck(g,Card.GetLinkAttribute)
end
function s.piercetg(e,c)
```

### Decode Talker Heatsoul (`61245672`)

Source: [Scripts/c61245672.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c61245672.lua)

```lua
end
function c61245672.lcheck(g)
	return g:GetClassCount(Card.GetLinkAttribute)==g:GetCount()
end
function c61245672.atkval(e,c)
```

### Union Carrier (`83152482`)

Source: [Scripts/c83152482.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c83152482.lua)

```lua
	local c1=g:GetFirst()
	local c2=g:GetNext()
	return c1:GetLinkAttribute()&c2:GetLinkAttribute()>0 or c1:GetLinkRace()&c2:GetLinkRace()>0
end
function c83152482.lmlimit(e)
```
