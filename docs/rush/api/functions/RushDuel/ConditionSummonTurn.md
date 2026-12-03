# RushDuel.ConditionSummonTurn

Alias: `RD.ConditionSummonTurn`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.ConditionSummonTurn(Effect e) -> bool
```

## Description

Condition callback for an effect usable during the turn its handler was Normal Summoned. It calls RD.IsSummonTurn on the handler and requires the Normal Summon reason, turn status and Rush summon-turn flag.

## Parameters

- `e` `Effect` — Effect whose handler was Normal Summoned.

## Returns

- `bool`: Whether the handler satisfies the Normal Summon turn requirement.

## Example

```lua
-- Royal Rebel's Blues (c120109004.lua) restricts its ignition effect this way.
e1:SetCondition(RD.ConditionSummonTurn)
```

## Source

[`Rush/Utilities/RDCondition.lua:436`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L436)

```lua
function RushDuel.ConditionSummonTurn(e)
	return RushDuel.IsSummonTurn(e:GetHandler())
end
```

## Used By

[Explore 159 Rush card scripts referencing `RushDuel.ConditionSummonTurn`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.ConditionSummonTurn).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Mad Rare Fitz](/examples/rush-cards/120310017) | `120310017` | [Rush/Scripts/c120310017.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120310017.lua) | 1 |
| [Freshberry Collaboration](/examples/rush-cards/120301071) | `120301071` | [Rush/Scripts/c120301071.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120301071.lua) | 1 |
| [Mad Rare Chreia](/examples/rush-cards/120310016) | `120310016` | [Rush/Scripts/c120310016.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120310016.lua) | 1 |
| [Lovely Wolf](/examples/rush-cards/120260046) | `120260046` | [Rush/Scripts/c120260046.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120260046.lua) | 1 |
| [Devil Foolish](/examples/rush-cards/120244026) | `120244026` | [Rush/Scripts/c120244026.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120244026.lua) | 1 |
| [Madrhea Amelo](/examples/rush-cards/120300028) | `120300028` | [Rush/Scripts/c120300028.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120300028.lua) | 1 |
| Plasmatic Model Smart Owl | `120285019` | [Rush/Scripts/c120285019.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120285019.lua) | 1 |
| Gilford the Legend | `120235029` | [Rush/Scripts/c120235029.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120235029.lua) | 1 |
| Mad Rare Maqui | `120310018` | [Rush/Scripts/c120310018.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120310018.lua) | 1 |
| Hydrangea the Shadow Flower Tea Master | `120304029` | [Rush/Scripts/c120304029.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120304029.lua) | 1 |
| Rurigra the Eternal | `120285028` | [Rush/Scripts/c120285028.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120285028.lua) | 1 |
| Goe Goe the Rumored Ninja | `120306029` | [Rush/Scripts/c120306029.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120306029.lua) | 1 |
| Cornetlass the Music Princess | `120287066` | [Rush/Scripts/c120287066.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120287066.lua) | 1 |
| Blue-Fang Teaser Burn Dragon | `120310012` | [Rush/Scripts/c120310012.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120310012.lua) | 1 |
| Jointech Leo | `120232002` | [Rush/Scripts/c120232002.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120232002.lua) | 1 |
| Iris the Rare Shadow Flower | `120228018` | [Rush/Scripts/c120228018.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120228018.lua) | 1 |
| Jointech Raptor | `120109021` | [Rush/Scripts/c120109021.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120109021.lua) | 1 |
| Lovely Ange | `120272026` | [Rush/Scripts/c120272026.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120272026.lua) | 1 |
| Hebe the Star Vassal | `120244015` | [Rush/Scripts/c120244015.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120244015.lua) | 1 |
| Legendary Saber | `120238010` | [Rush/Scripts/c120238010.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120238010.lua) | 1 |
| Celeb Rose Wiz | `120253008` | [Rush/Scripts/c120253008.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120253008.lua) | 1 |
| Stone Statues of the Mortar Cannons | `120310026` | [Rush/Scripts/c120310026.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120310026.lua) | 1 |
| Bandijo the Battle Ballad | `120228026` | [Rush/Scripts/c120228026.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120228026.lua) | 1 |
| Udzue the Frost-Purifying Purebreed | `120296001` | [Rush/Scripts/c120296001.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120296001.lua) | 1 |

:::

## Script Examples

### Mad Rare Fitz (`120310017`)

Source: [Rush/Scripts/c120310017.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120310017.lua)

```lua
	e1:SetType(EFFECT_TYPE_IGNITION)
	e1:SetRange(LOCATION_MZONE)
	e1:SetCondition(RD.ConditionSummonTurn)
	e1:SetTarget(cm.target)
	e1:SetOperation(cm.operation)
```

### Freshberry Collaboration (`120301071`)

Source: [Rush/Scripts/c120301071.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120301071.lua)

```lua
	e1:SetType(EFFECT_TYPE_IGNITION)
	e1:SetRange(LOCATION_MZONE)
	e1:SetCondition(RD.ConditionSummonTurn)
	e1:SetCost(cm.cost)
	e1:SetTarget(cm.target)
```

### Mad Rare Chreia (`120310016`)

Source: [Rush/Scripts/c120310016.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120310016.lua)

```lua
	e1:SetProperty(EFFECT_FLAG_PLAYER_TARGET)
	e1:SetRange(LOCATION_MZONE)
	e1:SetCondition(RD.ConditionSummonTurn)
	e1:SetCost(cm.cost)
	e1:SetTarget(cm.target)
```
