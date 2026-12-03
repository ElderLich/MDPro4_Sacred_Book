# Duel.GrabSelectedCard

## Signature

```lua
Duel.GrabSelectedCard() -> Group
```

## Description

Returns the current must-select cards as a Group and clears the core must-select list.

## Returns

- `Group`

## Source

- [`libduel.cpp:5007`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5007)
- [`Define/def.lua:3033`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3033)

## Used By

[Explore 1 Standard card script referencing `Duel.GrabSelectedCard`](/tools/script-explorer?format=standard&mode=code&q=Duel.GrabSelectedCard).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Reinzwurm Conquest | `84788710` | [Scripts/c84788710.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c84788710.lua) | 1 |

## Script Examples

### Reinzwurm Conquest (`84788710`)

Source: [Scripts/c84788710.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c84788710.lua)

```lua
	local lv=rg:GetSum(Card.GetLevel)
	local sg=Group.CreateGroup()
	local fg=Duel.GrabSelectedCard()
	if #fg>max or #(mg+fg)<min then return nil end
	--nothing changes while the materials are selected
```
