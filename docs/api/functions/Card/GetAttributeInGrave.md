# Card.GetAttributeInGrave

## Signature

```lua
Card.GetAttributeInGrave(Card c, [int player]) -> int
```

## Description

Returns the Attribute c is treated as having in the GY for player, defaulting to the current reason player.

## Parameters

- `c` `Card`
- `player` `int` optional - default: current reason player

## Returns

- `int`

## Source

- [`libcard.cpp:3489`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3489)
- [`Define/def.lua:374`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L374)

## Used By

[Explore 2 Standard card scripts referencing `Card.GetAttributeInGrave`](/tools/script-explorer?format=standard&mode=code&q=Card.GetAttributeInGrave).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Aerial Eater | `28143384` | [Scripts/c28143384.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c28143384.lua) | 1 |
| Transmodify | `5288597` | [Scripts/c5288597.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c5288597.lua) | 1 |

## Script Examples

### Aerial Eater (`28143384`)

Source: [Scripts/c28143384.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c28143384.lua)

```lua
end
function s.rselect(g)
	return g:GetClassCount(Card.GetAttributeInGrave)==1
end
function s.spcost(e,tp,eg,ep,ev,re,r,rp,chk)
```

### Transmodify (`5288597`)

Source: [Scripts/c5288597.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c5288597.lua)

```lua
	local lv=c:GetOriginalLevel()
	local rc=c:GetRaceInGrave()
	local att=c:GetAttributeInGrave()
	return bit.band(c:GetOriginalType(),TYPE_MONSTER)~=0 and lv>0 and c:IsFaceup() and c:IsAbleToGraveAsCost()
		and Duel.IsExistingMatchingCard(c5288597.spfilter,tp,LOCATION_DECK,0,1,nil,lv+1,rc,att,e,tp)
```
