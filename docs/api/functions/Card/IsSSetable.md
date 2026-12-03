# Card.IsSSetable

## Signature

```lua
Card.IsSSetable(Card c, [bool ignore_field]) -> bool
```

## Description

Checks whether c can be Set in a Spell & Trap Zone. If ignore_field is true, available zone checks are ignored.

## Parameters

- `c` `Card`
- `ignore_field` `bool` optional - default: false

## Returns

- `bool`

## Source

- [`libcard.cpp:3639`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3639)
- [`Define/def.lua:1314`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1314)

## Guided Examples

Learn how to use this function in context:

- [Trap Card Patterns](/learn/trap-card-patterns)

## Used By

[Explore 328 Standard card scripts referencing `Card.IsSSetable`](/tools/script-explorer?format=standard&mode=code&q=Card.IsSSetable).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Artmage Non-Finito](/examples/cards/74631897) | `74631897` | [Scripts/c74631897.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c74631897.lua) | 1 |
| [Ashtraja Susanoo](/examples/cards/17020474) | `17020474` | [Scripts/c17020474.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c17020474.lua) | 1 |
| [Illusion of the Winter Raven Witch](/examples/cards/31321471) | `31321471` | [Scripts/c31321471.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c31321471.lua) | 1 |
| [Albion the Branded Dragon](/examples/cards/87746184) | `87746184` | [Scripts/c87746184.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c87746184.lua) | 2 |
| [Stars Align Above the Shrine](/examples/cards/15306543) | `15306543` | [Scripts/c15306543.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c15306543.lua) | 1 |
| K9-EW Special Release Experiment | `26585784` | [Scripts/c26585784.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c26585784.lua) | 1 |
| Dracotail Mululu | `7375867` | [Scripts/c7375867.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c7375867.lua) | 1 |
| Divine Serpent Apophis | `97800311` | [Scripts/c97800311.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c97800311.lua) | 1 |
| Toadally Awesome | `90809975` | [Scripts/c90809975.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c90809975.lua) | 1 |
| Sinful Spoils of the White Forest | `3496543` | [Scripts/c3496543.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c3496543.lua) | 1 |
| Dracotail Faimena | `1498449` | [Scripts/c1498449.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c1498449.lua) | 1 |
| R.B. Shepherd's Crook | `80071619` | [Scripts/c80071619.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c80071619.lua) | 1 |
| Azamina Determination | `42201897` | [Scripts/c42201897.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c42201897.lua) | 1 |
| Mementomictlan | `43338320` | [Scripts/c43338320.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c43338320.lua) | 1 |
| Zenet Revelator Nefertari | `84512726` | [Scripts/c84512726.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c84512726.lua) | 1 |
| Dark Spell Regeneration | `12930501` | [Scripts/c12930501.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c12930501.lua) | 1 |
| Fabled Realm's Revival | `57775790` | [Scripts/c57775790.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c57775790.lua) | 1 |
| Sloppy Stasher Squirrel | `42081767` | [Scripts/c42081767.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c42081767.lua) | 1 |
| Scourge of the White Forest | `93723936` | [Scripts/c93723936.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c93723936.lua) | 1 |
| Hrimnir the Divine Follower | `49904658` | [Scripts/c49904658.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c49904658.lua) | 1 |
| Keel, Shipwright Fur Hire | `66736884` | [Scripts/c66736884.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c66736884.lua) | 1 |
| Sudden Thunder Swamp | `23611122` | [Scripts/c23611122.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c23611122.lua) | 1 |
| Amaze Attraction Thrill Train | `36591747` | [Scripts/c36591747.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c36591747.lua) | 1 |
| Abyss Actor - Superstar | `25629622` | [Scripts/c25629622.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c25629622.lua) | 1 |

:::

## Script Examples

### Artmage Non-Finito (`74631897`)

Source: [Scripts/c74631897.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c74631897.lua)

```lua
end
function s.setfilter(c)
	return c:IsSetCard(0x1cd) and c:IsType(TYPE_SPELL+TYPE_TRAP) and c:IsSSetable()
end
function s.settg(e,tp,eg,ep,ev,re,r,rp,chk)
```

### Ashtraja Susanoo (`17020474`)

Source: [Scripts/c17020474.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c17020474.lua)

```lua
function s.setfilter(c,e,tp)
	return c:IsType(TYPE_MONSTER) and c:IsCanBeSpecialSummoned(e,0,tp,false,false,POS_FACEDOWN) and Duel.GetLocationCount(tp,LOCATION_MZONE)>0
		or c:IsType(TYPE_TRAP) and c:IsSSetable()
end
function s.cspfilter(c)
```

### Illusion of the Winter Raven Witch (`31321471`)

Source: [Scripts/c31321471.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c31321471.lua)

```lua
	local c=e:GetHandler()
	local g=Duel.GetMatchingGroup(Card.IsAbleToHand,tp,0,LOCATION_ONFIELD,e:GetHandler())
	if chk==0 then return c:IsSSetable()
		and g:GetCount()>0 end
	Duel.SetOperationInfo(0,CATEGORY_LEAVE_GRAVE,c,1,0,0)
```
