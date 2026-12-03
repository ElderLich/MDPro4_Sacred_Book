# Duel.IsPlayerCanRelease

## Signature

```lua
Duel.IsPlayerCanRelease(int player, [Card c], [int reason]) -> bool
```

## Description

Checks whether player can release cards at all, or whether player can release c for reason.
When c is supplied and reason is omitted, the core uses REASON_COST.

## Parameters

- `player` `int`
- `c` `Card` optional
- `reason` `int` optional - default: REASON_COST

## Returns

- `bool`

## Source

- [`libduel.cpp:5058`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5058)
- [`Define/def.lua:3424`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3424)

## Used By

[Explore 5 Standard card scripts referencing `Duel.IsPlayerCanRelease`](/tools/script-explorer?format=standard&mode=code&q=Duel.IsPlayerCanRelease).

::: details Browse 5 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Nibiru, the Primal Being | `27204311` | [Scripts/c27204311.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c27204311.lua) | 1 |
| Ame no Habakiri no Mitsurugi | `13332685` | [Scripts/c13332685.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c13332685.lua) | 1 |
| Mitsurugi Sacred Boundary | `12210097` | [Scripts/c12210097.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c12210097.lua) | 1 |
| Vendread Reunion | `2266498` | [Scripts/c2266498.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c2266498.lua) | 1 |
| EMERGENCY! | `61292243` | [Scripts/c61292243.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c61292243.lua) | 1 |

:::

## Script Examples

### Nibiru, the Primal Being (`27204311`)

Source: [Scripts/c27204311.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c27204311.lua)

```lua
	local g=Duel.GetMatchingGroup(Card.IsFaceup,tp,LOCATION_MZONE,LOCATION_MZONE,nil)
	if chk==0 then return g:GetCount()>0 and Duel.GetMZoneCount(tp,g)>0 and Duel.GetMZoneCount(1-tp,g,tp)>0
		and Duel.IsPlayerCanRelease(tp)
		and Duel.IsPlayerCanSpecialSummonCount(tp,2)
		and e:GetHandler():IsCanBeSpecialSummoned(e,0,tp,false,false)
```

### Ame no Habakiri no Mitsurugi (`13332685`)

Source: [Scripts/c13332685.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c13332685.lua)

```lua
function s.sptg(e,tp,eg,ep,ev,re,r,rp,chk)
	if chk==0 then return Duel.GetLocationCount(tp,LOCATION_MZONE)>0
		and Duel.IsExistingMatchingCard(s.spfilter,tp,LOCATION_DECK,0,1,nil,e,tp) and Duel.IsPlayerCanRelease(tp) end
	Duel.SetOperationInfo(0,CATEGORY_SPECIAL_SUMMON,nil,1,tp,LOCATION_DECK)
end
```

### Mitsurugi Sacred Boundary (`12210097`)

Source: [Scripts/c12210097.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c12210097.lua)

```lua
	if chkc then return chkc:IsLocation(LOCATION_GRAVE) and chkc:IsControler(tp) and s.tdfilter(chkc) end
	if chk==0 then return Duel.IsExistingTarget(s.tdfilter,tp,LOCATION_GRAVE,0,4,nil)
		and (Duel.GetFieldGroup(tp,0,LOCATION_MZONE)==0 or Duel.IsPlayerCanRelease(1-tp)) end
	Duel.Hint(HINT_SELECTMSG,tp,HINTMSG_TODECK)
	local g=Duel.SelectTarget(tp,s.tdfilter,tp,LOCATION_GRAVE,0,4,4,nil)
```
