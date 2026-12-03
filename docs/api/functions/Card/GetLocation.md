# Card.GetLocation

## Signature

```lua
Card.GetLocation(Card c) -> int
```

## Description

Returns c's current location, or 0 if c is currently treated as not being on the field.

## Parameters

- `c` `Card`

## Returns

- `int`

## Source

- [`libcard.cpp:3521`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3521)
- [`Define/def.lua:535`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L535)

## Used By

[Explore 23 Standard card scripts referencing `Card.GetLocation`](/tools/script-explorer?format=standard&mode=code&q=Card.GetLocation).

::: details Browse 23 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Bujinki Ahashima](/examples/cards/71095768) | `71095768` | [Scripts/c71095768.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c71095768.lua) | 1 |
| Goblin Biker Grand Crisis | `15094540` | [Scripts/c15094540.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c15094540.lua) | 2 |
| Raidraptor - Rising Rebellion Falcon | `71222868` | [Scripts/c71222868.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c71222868.lua) | 1 |
| Daigusto Laplampilica | `76937326` | [Scripts/c76937326.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c76937326.lua) | 1 |
| Amazement Abomination Arlekino | `31600845` | [Scripts/c31600845.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c31600845.lua) | 1 |
| EN - Engage Neo Space | `80170678` | [Scripts/c80170678.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c80170678.lua) | 1 |
| Ninjitsu Art Notebook of Mystery | `95545183` | [Scripts/c95545183.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c95545183.lua) | 1 |
| Gold Pride - Nytro Head | `59900655` | [Scripts/c59900655.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c59900655.lua) | 2 |
| Rage Rose Witch | `33955120` | [Scripts/c33955120.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c33955120.lua) | 1 |
| Infinite Light | `72883039` | [Scripts/c72883039.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c72883039.lua) | 1 |
| Springans Ship - Exblowrer | `62941499` | [Scripts/c62941499.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c62941499.lua) | 1 |
| Mathmech Division | `89743495` | [Scripts/c89743495.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c89743495.lua) | 1 |
| T.G. Trident Launcher | `50750868` | [Scripts/c50750868.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c50750868.lua) | 1 |
| Cybernetic Horizon | `63031396` | [Scripts/c63031396.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c63031396.lua) | 1 |
| Parametalfoes Fusion | `58549532` | [Scripts/c58549532.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c58549532.lua) | 2 |
| The Bystial Aluber | `45005708` | [Scripts/c45005708.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c45005708.lua) | 1 |
| Spell Gear | `313513` | [Scripts/c313513.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c313513.lua) | 1 |
| Super Soldier Synthesis | `45948430` | [Scripts/c45948430.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c45948430.lua) | 1 |
| Mikazukinoyaiba, the Moon Fang Dragon | `85753549` | [Scripts/c85753549.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c85753549.lua) | 1 |
| Traptrix Genlisea | `88078306` | [Scripts/c88078306.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c88078306.lua) | 1 |
| Theinen the Great Sphinx | `87997872` | [Scripts/c87997872.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c87997872.lua) | 1 |
| Foolish Trap Hole | `10529441` | [Scripts/c10529441.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c10529441.lua) | 1 |
| Dances with Beasts | `33298291` | [Scripts/c33298291.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c33298291.lua) | 1 |

:::

## Script Examples

### Bujinki Ahashima (`71095768`)

Source: [Scripts/c71095768.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c71095768.lua)

```lua
end
function c71095768.fselect(g,tp)
	return g:GetClassCount(Card.GetLocation)==g:GetCount() and g:GetClassCount(Card.GetLevel)==1
		and Duel.IsExistingMatchingCard(Card.IsXyzSummonable,tp,LOCATION_EXTRA,0,1,nil,g,2,2)
end
```

### Goblin Biker Grand Crisis (`15094540`)

Source: [Scripts/c15094540.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c15094540.lua)

```lua
end
function s.rmfilter1(c,tp)
	local loc=c:GetLocation()
	return c:IsFaceupEx() and c:IsSetCard(0xac) and c:IsType(TYPE_MONSTER) and c:IsAbleToRemove()
		and Duel.IsExistingTarget(s.rmfilter2,tp,0,loc,1,nil)
```

### Raidraptor - Rising Rebellion Falcon (`71222868`)

Source: [Scripts/c71222868.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c71222868.lua)

```lua
end
function s.damval1(c)
	if c:GetLocation()~=LOCATION_MZONE then return end
	return math.max(0,c:GetTextAttack())
end
```
