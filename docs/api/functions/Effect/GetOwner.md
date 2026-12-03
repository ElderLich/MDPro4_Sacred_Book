# Effect.GetOwner

## Signature

```lua
Effect.GetOwner(Effect e) -> Card
```

## Description

Returns the card that owns e.

## Parameters

- `e` `Effect`

## Returns

- `Card`

## Source

- [`libeffect.cpp:642`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libeffect.cpp#L642)
- [`Define/def.lua:3714`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3714)

## Used By

Shared method names are attributed using the namespace or evidence of the receiver's type in the Lua source. [Search all uses of `GetOwner`, including unresolved receivers](/tools/script-explorer?format=standard&mode=code&q=GetOwner).

[Explore 108 Standard card scripts referencing `Effect.GetOwner`](/tools/script-explorer?format=standard&mode=code&q=Effect.GetOwner).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Camelot, Realm of Noble Knights and Noble Arms](/examples/cards/15635751) | `15635751` | [Scripts/c15635751.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c15635751.lua) | 1 |
| [Dracotail Shaulas](/examples/cards/42125140) | `42125140` | [Scripts/c42125140.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c42125140.lua) | 3 |
| Trickstar Light Arena | `63492244` | [Scripts/c63492244.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c63492244.lua) | 1 |
| Trickstar Light Stage | `35371948` | [Scripts/c35371948.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c35371948.lua) | 1 |
| Dracotail Arthalion | `33760966` | [Scripts/c33760966.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c33760966.lua) | 3 |
| Galaxy-Eyes Photon Dragon | `93717133` | [Scripts/c93717133.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c93717133.lua) | 3 |
| Heavy Interlock | `20071842` | [Scripts/c20071842.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c20071842.lua) | 1 |
| Metaltron XII, the True Dracombatant | `57761191` | [Scripts/c57761191.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c57761191.lua) | 2 |
| Dracotail Gulamel | `79755671` | [Scripts/c79755671.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c79755671.lua) | 3 |
| Shichi-Go-San | `11035075` | [Scripts/c11035075.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c11035075.lua) | 2 |
| Rapid Trigger | `67526112` | [Scripts/c67526112.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c67526112.lua) | 1 |
| The Winged Dragon of Ra - Sphere Mode | `10000080` | [Scripts/c10000080.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c10000080.lua) | 2 |
| Paleozoic Cambroraster | `36346532` | [Scripts/c36346532.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c36346532.lua) | 1 |
| Castle of Vampire | `70777807` | [Scripts/c70777807.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c70777807.lua) | 1 |
| Majestic Star Dragon | `7841112` | [Scripts/c7841112.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c7841112.lua) | 3 |
| Traptrix Pinguicula | `1688285` | [Scripts/c1688285.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c1688285.lua) | 1 |
| Qliphort Genius | `22423493` | [Scripts/c22423493.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c22423493.lua) | 1 |
| Archfiend Emperor | `48469380` | [Scripts/c48469380.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c48469380.lua) | 1 |
| Goblin Freefall Squad | `85123771` | [Scripts/c85123771.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c85123771.lua) | 1 |
| Silent Magician, the Silent Fighter | `99522650` | [Scripts/c99522650.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c99522650.lua) | 1 |
| Titaniklad the Ash Dragon | `41373230` | [Scripts/c41373230.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c41373230.lua) | 1 |
| Salamangreat Burning Shell | `28534130` | [Scripts/c28534130.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c28534130.lua) | 1 |
| Sinful Spoils of Doom - Rciela | `16240772` | [Scripts/c16240772.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c16240772.lua) | 1 |
| Crimson Nova the Dark Cubic Lord | `30270176` | [Scripts/c30270176.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c30270176.lua) | 3 |

:::

## Script Examples

### Camelot, Realm of Noble Knights and Noble Arms (`15635751`)

Source: [Scripts/c15635751.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c15635751.lua)

```lua
		Duel.BreakEffect()
	end
	Duel.MoveToField(e:GetOwner(),tp,tp,LOCATION_FZONE,POS_FACEUP,true)
	e:Reset()
end
```

### Dracotail Shaulas (`42125140`)

Source: [Scripts/c42125140.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c42125140.lua)

```lua
function s.MergedDelayEventCheck1_ToSingleCard(e,tp,eg,ep,ev,re,r,rp)
	local g=e:GetLabelObject()
	local c=e:GetOwner()
	g:Merge(eg)
	if Duel.CheckEvent(EVENT_MOVE) then
```

### Trickstar Light Arena (`63492244`)

Source: [Scripts/c63492244.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c63492244.lua)

```lua
end
function c63492244.relcon(e)
	return e:GetOwner():IsHasCardTarget(e:GetHandler()) and e:GetHandler():GetFlagEffect(63492244)~=0
end
function c63492244.endcon(e,tp,eg,ep,ev,re,r,rp)
```
