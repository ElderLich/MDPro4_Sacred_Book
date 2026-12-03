# Effect.IsHasCategory

## Signature

```lua
Effect.IsHasCategory(Effect e, int cate) -> bool
```

## Description

Checks whether e's category bitmask contains cate.

## Parameters

- `e` `Effect`
- `cate` `int`

## Returns

- `bool`

## Source

- [`libeffect.cpp:654`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libeffect.cpp#L654)
- [`Define/def.lua:3780`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3780)

## Used By

[Explore 43 Standard card scripts referencing `Effect.IsHasCategory`](/tools/script-explorer?format=standard&mode=code&q=Effect.IsHasCategory).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Deftero Enneacraft - "alazoneIA"](/examples/cards/92171126) | `92171126` | [Scripts/c92171126.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c92171126.lua) | 2 |
| [Enneacraft - Archa.TAIL](/examples/cards/81237046) | `81237046` | [Scripts/c81237046.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c81237046.lua) | 1 |
| Artmage Pact -Awakening- | `23599634` | [Scripts/c23599634.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c23599634.lua) | 2 |
| Final Journey of the Soul | `85121747` | [Scripts/c85121747.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c85121747.lua) | 1 |
| Ekto Enneacraft - "tromarIA" | `29570824` | [Scripts/c29570824.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c29570824.lua) | 1 |
| Trito Enneacraft - "exapatisIA" | `44716748` | [Scripts/c44716748.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c44716748.lua) | 2 |
| Branded Retribution | `17751597` | [Scripts/c17751597.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c17751597.lua) | 1 |
| Meklord Emperor Wisel - Synchro Absorption | `30221870` | [Scripts/c30221870.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c30221870.lua) | 1 |
| Underworld Goddess of the Closed World | `98127546` | [Scripts/c98127546.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c98127546.lua) | 1 |
| Shooting Star Dragon | `24696097` | [Scripts/c24696097.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c24696097.lua) | 1 |
| Karin the Celestial Sage of the Highest Heights | `23956724` | [Scripts/c23956724.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c23956724.lua) | 1 |
| Dragonroid | `9069157` | [Scripts/c9069157.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c9069157.lua) | 2 |
| Evil★Twin GG EZ | `34365442` | [Scripts/c34365442.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c34365442.lua) | 1 |
| Stardust Dragon | `44508094` | [Scripts/c44508094.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c44508094.lua) | 1 |
| Mind Mirror Force | `66247039` | [Scripts/c66247039.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c66247039.lua) | 1 |
| D/D/D Wave High King Caesar | `79559912` | [Scripts/c79559912.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c79559912.lua) | 1 |
| Derk, Longing for the Blue Skies | `46708514` | [Scripts/c46708514.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c46708514.lua) | 1 |
| Cyber Angel Vrash | `78316184` | [Scripts/c78316184.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c78316184.lua) | 1 |
| Armament Reincarnation | `53770666` | [Scripts/c53770666.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c53770666.lua) | 1 |
| Tearlaments Rulkallos | `84330567` | [Scripts/c84330567.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c84330567.lua) | 1 |
| Candelato, the Phantom Beast of Light | `8315896` | [Scripts/c8315896.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c8315896.lua) | 2 |
| Vendread Chimera | `13482075` | [Scripts/c13482075.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c13482075.lua) | 1 |
| Branded Lost | `18973184` | [Scripts/c18973184.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c18973184.lua) | 2 |
| Cielo, the Night Sky of Raise Moon - No More Bets! | `73090586` | [Scripts/c73090586.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c73090586.lua) | 2 |

:::

## Script Examples

### Deftero Enneacraft - "alazoneIA" (`92171126`)

Source: [Scripts/c92171126.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c92171126.lua)

```lua
end
function s.thcon2(e,tp,eg,ep,ev,re,r,rp)
	local ex4=re:IsHasCategory(CATEGORY_DRAW)
	local ex5=re:IsHasCategory(CATEGORY_SEARCH)
	return ep==1-tp and (ex4 or ex5) and e:GetHandler():IsFacedown()
```

### Enneacraft - Archa.TAIL (`81237046`)

Source: [Scripts/c81237046.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c81237046.lua)

```lua
function s.indcon(e,tp,eg,ep,ev,re,r,rp)
	if e:GetHandler():IsStatus(STATUS_BATTLE_DESTROYED) or not Duel.IsChainNegatable(ev) then return false end
	if re:IsHasCategory(CATEGORY_NEGATE)
		and Duel.GetChainInfo(ev-1,CHAININFO_TRIGGERING_EFFECT):IsHasType(EFFECT_TYPE_ACTIVATE) then return false end
	local ex,tg,tc=Duel.GetOperationInfo(ev,CATEGORY_DESTROY)
```

### Artmage Pact -Awakening- (`23599634`)

Source: [Scripts/c23599634.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c23599634.lua)

```lua
	local p=e:GetHandlerPlayer()
	local te,tp=Duel.GetChainInfo(ct,CHAININFO_TRIGGERING_EFFECT,CHAININFO_TRIGGERING_PLAYER)
	return p==tp and te:IsHasCategory(CATEGORY_FUSION_SUMMON)
end
function s.limfilter(c,tp)
```
