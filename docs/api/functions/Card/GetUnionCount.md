# Card.GetUnionCount

## Signature

```lua
Card.GetUnionCount(Card c) -> int,int
```

## Description

Returns two values for c: the number of modern Union cards equipped to it, then the number of old Union cards equipped to it.
The local core counts equipped cards with TYPE_UNION plus EFFECT_UNION_STATUS or EFFECT_OLDUNION_STATUS.

## Parameters

- `c` `Card` - Monster whose equipped Union cards should be counted.

## Returns

- `int` - Number of equipped modern Union cards.
- `int` - Number of equipped old Union cards.

## Source

- [`libcard.cpp:3581`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3581)
- [`Define/def.lua:913`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L913)

## Guided Examples

Learn how to use this function in context:

- [Union Monsters](/learn/union-monsters)

## Used By

[Explore 19 Standard card scripts referencing `Card.GetUnionCount`](/tools/script-explorer?format=standard&mode=code&q=Card.GetUnionCount).

::: details Browse 19 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Burning Beast | `59364406` | [Scripts/c59364406.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c59364406.lua) | 1 |
| Buster Blaster | `63676256` | [Scripts/c63676256.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c63676256.lua) | 1 |
| Kiryu | `84814897` | [Scripts/c84814897.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c84814897.lua) | 1 |
| Zombie Tiger | `47693640` | [Scripts/c47693640.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c47693640.lua) | 1 |
| Spirit of the Six Samurai | `65685470` | [Scripts/c65685470.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c65685470.lua) | 1 |
| Armor Breaker | `87798440` | [Scripts/c87798440.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c87798440.lua) | 1 |
| Oilman | `31768112` | [Scripts/c31768112.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c31768112.lua) | 1 |
| Des Dendle | `12965761` | [Scripts/c12965761.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c12965761.lua) | 1 |
| Freezing Beast | `85359414` | [Scripts/c85359414.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c85359414.lua) | 1 |
| Trigon | `48568432` | [Scripts/c48568432.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c48568432.lua) | 1 |
| Second Goblin | `19086954` | [Scripts/c19086954.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c19086954.lua) | 1 |
| Vylon Pentachloro | `47228077` | [Scripts/c47228077.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c47228077.lua) | 1 |
| Protective Soul Ailin | `11678191` | [Scripts/c11678191.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c11678191.lua) | 1 |
| Vylon Tesseract | `84313685` | [Scripts/c84313685.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c84313685.lua) | 1 |
| Metallizing Parasite - Lunatite | `7369217` | [Scripts/c7369217.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c7369217.lua) | 1 |
| Metallizing Parasite - Soltite | `87564935` | [Scripts/c87564935.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c87564935.lua) | 1 |
| Pitch-Dark Dragon | `47415292` | [Scripts/c47415292.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c47415292.lua) | 1 |
| Koitsu | `69456283` | [Scripts/c69456283.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c69456283.lua) | 1 |
| Doitsu | `57062206` | [Scripts/c57062206.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c57062206.lua) | 1 |

:::

## Script Examples

### Burning Beast (`59364406`)

Source: [Scripts/c59364406.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c59364406.lua)

```lua
end
function c59364406.filter(c)
	return c:IsFaceup() and c:IsCode(85359414) and c:GetUnionCount()==0
end
function c59364406.eqtg(e,tp,eg,ep,ev,re,r,rp,chk,chkc)
```

### Buster Blaster (`63676256`)

Source: [Scripts/c63676256.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c63676256.lua)

```lua
c63676256.old_union=true
function c63676256.filter(c)
	return c:IsFaceup() and c:GetUnionCount()==0
end
function c63676256.eqtg(e,tp,eg,ep,ev,re,r,rp,chk,chkc)
```

### Kiryu (`84814897`)

Source: [Scripts/c84814897.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c84814897.lua)

```lua
end
function c84814897.filter(c)
	return c:IsFaceup() and c:IsCode(11321183) and c:GetUnionCount()==0
end
function c84814897.eqtg(e,tp,eg,ep,ev,re,r,rp,chk,chkc)
```
