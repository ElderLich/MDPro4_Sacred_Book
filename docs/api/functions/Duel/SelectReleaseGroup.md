# Duel.SelectReleaseGroup

## Signature

```lua
Duel.SelectReleaseGroup(int sel_player, [function|nil f], int min, int max, [Card|Group|nil ex], ... any) -> Group
```

## Description

Lets player select min to max releasable cards matching f, excluding ex, and returns the selected Group.
Extra arguments after ex are passed to f after the Card argument.

## Parameters

- `sel_player` `int`
- `f` `function|nil` optional
- `min` `int`
- `max` `int`
- `ex` `Card|Group|nil` optional
- `...` `any`

## Returns

- `Group`

## Source

- [`libduel.cpp:4981`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4981)
- [`Define/def.lua:2816`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2816)

## Used By

[Explore 433 Standard card scripts referencing `Duel.SelectReleaseGroup`](/tools/script-explorer?format=standard&mode=code&q=Duel.SelectReleaseGroup).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Goyo Emperor](/examples/cards/59255742) | `59255742` | [Scripts/c59255742.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c59255742.lua) | 1 |
| [Meteoroa Drytron](/examples/cards/24166324) | `24166324` | [Scripts/c24166324.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c24166324.lua) | 1 |
| [Mitsurugi Magatama](/examples/cards/76725398) | `76725398` | [Scripts/c76725398.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c76725398.lua) | 1 |
| Amazoness Swordmaster | `90139089` | [Scripts/c90139089.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c90139089.lua) | 1 |
| Mixeroid | `71340250` | [Scripts/c71340250.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c71340250.lua) | 1 |
| Frightfur Meister | `77522571` | [Scripts/c77522571.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c77522571.lua) | 1 |
| Mecha Phantom Beast Auroradon | `44097050` | [Scripts/c44097050.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c44097050.lua) | 2 |
| Xtra HERO Cross Crusader | `58004362` | [Scripts/c58004362.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c58004362.lua) | 1 |
| Laevateinn the Burning Blade | `6260560` | [Scripts/c6260560.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c6260560.lua) | 1 |
| D/D Vice Typhon | `59123937` | [Scripts/c59123937.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c59123937.lua) | 1 |
| Master Spirit Tech Force - Pendulum Ruler | `68508433` | [Scripts/c68508433.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c68508433.lua) | 1 |
| Supreme King Z-ARC - Synchro Universe | `48654267` | [Scripts/c48654267.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c48654267.lua) | 1 |
| Prompthorn | `50548657` | [Scripts/c50548657.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c50548657.lua) | 1 |
| Dangers of the Divine | `22082432` | [Scripts/c22082432.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c22082432.lua) | 1 |
| Altergeist Memorygant | `23790299` | [Scripts/c23790299.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c23790299.lua) | 1 |
| Commander Souza, Swordmaster | `72867001` | [Scripts/c72867001.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c72867001.lua) | 1 |
| Scourge of the White Forest | `93723936` | [Scripts/c93723936.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c93723936.lua) | 1 |
| Infernity Paranoia | `86547356` | [Scripts/c86547356.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c86547356.lua) | 1 |
| Neiroy, the Dream Mirror Traitor | `90176467` | [Scripts/c90176467.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c90176467.lua) | 1 |
| Allied Code Talker @Ignister | `39138610` | [Scripts/c39138610.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c39138610.lua) | 1 |
| Raviel, Lord of Phantasms - Shimmering Scraper | `28651380` | [Scripts/c28651380.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c28651380.lua) | 1 |
| Infernoid Piaty | `25811989` | [Scripts/c25811989.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c25811989.lua) | 1 |
| Lev Shaddoll Fusion | `34950192` | [Scripts/c34950192.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c34950192.lua) | 1 |
| Soul of the Supreme Celestial King | `76840111` | [Scripts/c76840111.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c76840111.lua) | 1 |

:::

## Script Examples

### Goyo Emperor (`59255742`)

Source: [Scripts/c59255742.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c59255742.lua)

```lua
	local g=eg:Filter(c59255742.filter,nil,tp)
	if chk==0 then return Duel.CheckReleaseGroup(tp,c59255742.costfilter,1,nil,tp,g) end
	local g=Duel.SelectReleaseGroup(tp,c59255742.costfilter,1,1,nil,tp,g)
	Duel.Release(g,REASON_COST)
end
```

### Meteoroa Drytron (`24166324`)

Source: [Scripts/c24166324.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c24166324.lua)

```lua
function s.thcost(e,tp,eg,ep,ev,re,r,rp,chk)
	if chk==0 then return Duel.CheckReleaseGroup(tp,s.rlfilter,1,nil) end
	local g=Duel.SelectReleaseGroup(tp,s.rlfilter,1,1,nil)
	Duel.Release(g,REASON_COST)
end
```

### Mitsurugi Magatama (`76725398`)

Source: [Scripts/c76725398.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c76725398.lua)

```lua
			e:SetCategory(CATEGORY_DESTROY)
			e:SetProperty(EFFECT_FLAG_CARD_TARGET)
			local g=Duel.SelectReleaseGroup(tp,s.cfilter,1,1,nil,tp)
			aux.UseExtraReleaseCount(g,tp)
			Duel.Release(g,REASON_COST)
```
