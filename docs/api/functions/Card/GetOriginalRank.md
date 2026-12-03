# Card.GetOriginalRank

## Signature

```lua
Card.GetOriginalRank(Card c) -> int
```

## Description

Returns c's printed Rank from card data, or 0 if c is not an Xyz Monster.

## Parameters

- `c` `Card`

## Returns

- `int`

## Source

- [`libcard.cpp:3465`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3465)
- [`Define/def.lua:234`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L234)

## Used By

[Explore 9 Standard card scripts referencing `Card.GetOriginalRank`](/tools/script-explorer?format=standard&mode=code&q=Card.GetOriginalRank).

::: details Browse 9 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Clown Crew Finale | `84031736` | [Scripts/c84031736.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c84031736.lua) | 2 |
| Zaborg the Mega Monarch | `87602890` | [Scripts/c87602890.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c87602890.lua) | 1 |
| Steel Star Regulator | `32986898` | [Scripts/c32986898.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c32986898.lua) | 1 |
| Voloferniges, the Darkest Dragon Doomrider | `38694052` | [Scripts/c38694052.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c38694052.lua) | 1 |
| Abduction | `21846145` | [Scripts/c21846145.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c21846145.lua) | 2 |
| F.A. Turbo Charger | `75059201` | [Scripts/c75059201.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c75059201.lua) | 2 |
| F.A. Whip Crosser | `49655592` | [Scripts/c49655592.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c49655592.lua) | 1 |
| F.A. Hang On Mach | `93449450` | [Scripts/c93449450.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c93449450.lua) | 1 |
| F.A. Sonic Meister | `67045745` | [Scripts/c67045745.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c67045745.lua) | 1 |

:::

## Script Examples

### Clown Crew Finale (`84031736`)

Source: [Scripts/c84031736.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c84031736.lua)

```lua
	if c:GetOriginalLevel()>0 then
		return c:GetOriginalLevel()
	elseif c:GetOriginalRank()>0 then
		return c:GetOriginalRank()
	elseif c:GetLink()>0 then
```

### Zaborg the Mega Monarch (`87602890`)

Source: [Scripts/c87602890.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c87602890.lua)

```lua
		local lv=tc:GetOriginalLevel()
		if tc:IsType(TYPE_XYZ) then
			lv=tc:GetOriginalRank()
		end
		Duel.Hint(HINT_SELECTMSG,tp,HINTMSG_TOGRAVE)
```

### Steel Star Regulator (`32986898`)

Source: [Scripts/c32986898.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c32986898.lua)

```lua
		local lk
		if tc:IsType(TYPE_XYZ) then
			lk=tc:GetOriginalRank()
		else
			lk=tc:GetOriginalLevel()
```
