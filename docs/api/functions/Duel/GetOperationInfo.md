# Duel.GetOperationInfo

## Signature

```lua
Duel.GetOperationInfo(int chainc, int category) -> bool,Group|nil,int|nil,int|nil,int|nil
```

## Description

Returns operation information recorded for category on chainc.
The first return value is false when that category is not recorded. Otherwise, the remaining values correspond to Duel.SetOperationInfo: targets, count, target_player, and target_param.
Use this in response checks that need to inspect what a Chain Link announced, such as whether it is expected to destroy cards, move cards from a location, or change LP.

## How To Use It

Use this in response checks or follow-up operations that need to read what a Chain Link announced with `Duel.SetOperationInfo`.

```lua
local ex,g,ct,p,loc=Duel.GetOperationInfo(ev,CATEGORY_TOHAND)
if ex and bit.band(loc or 0,LOCATION_DECK)~=0 then
    -- the Chain Link announced adding from the Deck
end
```

The first return value is false when that category was not recorded. The remaining values mirror the `targets`, `count`, `target_player`, and `target_param` arguments.

## Related Functions

- [Duel.SetOperationInfo](/api/functions/Duel/SetOperationInfo)
- [Effect.SetCategory](/api/functions/Effect/SetCategory)
- [Duel.GetChainInfo](/api/functions/Duel/GetChainInfo)

## Parameters

- `chainc` `int` - Chain Link number to inspect. Use 0 for the current Chain Link.
- `category` `int` - CATEGORY_* flag whose operation info should be read.

## Returns

- `bool` - true if operation info for category exists; false if not.
- `Group|nil` - Recorded target cards, or nil when only count/player/param were recorded.
- `int|nil` - Recorded expected count.
- `int|nil` - Recorded target player.
- `int|nil` - Recorded category-specific parameter, often a location or amount.

## Source

- [`libduel.cpp:5013`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5013)
- [`Define/def.lua:3084`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3084)

## Guided Examples

Learn how to use this function in context:

- [Categories, Properties, And Hint Timing](/learn/categories-properties-and-hints)
- [Client UI And Prompt Behavior](/learn/client-ui-and-prompt-behavior)
- [LP Recovery and Effect Damage](/learn/lp-recovery-and-damage)

## Used By

[Explore 73 Standard card scripts referencing `Duel.GetOperationInfo`](/tools/script-explorer?format=standard&mode=code&q=Duel.GetOperationInfo).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Enneacraft - Archa.TAIL](/examples/cards/81237046) | `81237046` | [Scripts/c81237046.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c81237046.lua) | 1 |
| Final Journey of the Soul | `85121747` | [Scripts/c85121747.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c85121747.lua) | 1 |
| Ruddy Rose Dragon | `40139997` | [Scripts/c40139997.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c40139997.lua) | 1 |
| Keaf, Murk of the Ghoti | `99529628` | [Scripts/c99529628.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c99529628.lua) | 2 |
| Raiza the Mega Monarch | `69327790` | [Scripts/c69327790.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c69327790.lua) | 2 |
| Meklord Emperor Wisel - Synchro Absorption | `30221870` | [Scripts/c30221870.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c30221870.lua) | 1 |
| Underworld Goddess of the Closed World | `98127546` | [Scripts/c98127546.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c98127546.lua) | 1 |
| Shooting Star Dragon | `24696097` | [Scripts/c24696097.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c24696097.lua) | 1 |
| Karin the Celestial Sage of the Highest Heights | `23956724` | [Scripts/c23956724.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c23956724.lua) | 1 |
| Evil★Twin GG EZ | `34365442` | [Scripts/c34365442.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c34365442.lua) | 1 |
| Stardust Dragon | `44508094` | [Scripts/c44508094.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c44508094.lua) | 1 |
| Baxia, Brightness of the Yang Zing | `83755611` | [Scripts/c83755611.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c83755611.lua) | 2 |
| Shield Handler | `93655221` | [Scripts/c93655221.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c93655221.lua) | 1 |
| Mind Mirror Force | `66247039` | [Scripts/c66247039.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c66247039.lua) | 1 |
| Van'Dalgyon the Dark Dragon Lord | `24857466` | [Scripts/c24857466.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c24857466.lua) | 2 |
| Salamangreat Charge | `83533296` | [Scripts/c83533296.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c83533296.lua) | 2 |
| Meklord Astro Dragon Asterisk | `38522377` | [Scripts/c38522377.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c38522377.lua) | 1 |
| Cyber Angel Vrash | `78316184` | [Scripts/c78316184.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c78316184.lua) | 1 |
| Atomic Scrap Dragon | `92361635` | [Scripts/c92361635.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c92361635.lua) | 2 |
| Tip of the Tinying Tongue | `85640370` | [Scripts/c85640370.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c85640370.lua) | 1 |
| Scrap Twin Dragon | `50278554` | [Scripts/c50278554.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c50278554.lua) | 2 |
| Reptilianne Recoil | `17000165` | [Scripts/c17000165.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c17000165.lua) | 2 |
| Vendread Chimera | `13482075` | [Scripts/c13482075.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c13482075.lua) | 1 |
| Number 39: Utopia Beyond | `21521304` | [Scripts/c21521304.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c21521304.lua) | 2 |

:::

## Script Examples

### Enneacraft - Archa.TAIL (`81237046`)

Source: [Scripts/c81237046.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c81237046.lua)

```lua
	if re:IsHasCategory(CATEGORY_NEGATE)
		and Duel.GetChainInfo(ev-1,CHAININFO_TRIGGERING_EFFECT):IsHasType(EFFECT_TYPE_ACTIVATE) then return false end
	local ex,tg,tc=Duel.GetOperationInfo(ev,CATEGORY_DESTROY)
	return ex and tg~=nil and tc+tg:FilterCount(Card.IsOnField,nil)-tg:GetCount()>0
		and ep~=tp and e:GetHandler():IsFacedown()
```

### Final Journey of the Soul (`85121747`)

Source: [Scripts/c85121747.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c85121747.lua)

```lua
end
function s.condition(e,tp,eg,ep,ev,re,r,rp)
	local ex,g,gc,dp,dv=Duel.GetOperationInfo(ev,CATEGORY_SPECIAL_SUMMON)
	return ((ex and (dv&LOCATION_GRAVE==LOCATION_GRAVE or g and g:IsExists(s.cfilter,1,nil)))
		or re:IsHasCategory(CATEGORY_GRAVE_SPSUMMON))
```

### Ruddy Rose Dragon (`40139997`)

Source: [Scripts/c40139997.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c40139997.lua)

```lua
function c40139997.discon(e,tp,eg,ep,ev,re,r,rp)
	if e:GetHandler():IsStatus(STATUS_BATTLE_DESTROYED) or not Duel.IsChainNegatable(ev) or ep==tp then return false end
	local ex,tg,tc=Duel.GetOperationInfo(ev,CATEGORY_DESTROY)
	return ex and (tg~=nil or tc>0)
end
```
