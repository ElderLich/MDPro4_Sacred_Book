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

- `D:\Programs\GitHub\ygopro-core\libduel.cpp:5007`

## Used By

Generated from the local `Scripts/` folder and `cards.cdb`.

- Detected in **1** indexed script(s).
- Search this function in the [Script Explorer](/tools/script-explorer?format=standard&mode=code&q=Duel.GrabSelectedCard) with `Duel.GrabSelectedCard`.

| Card | ID | Script | Detected Calls |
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
