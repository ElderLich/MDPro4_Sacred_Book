# Card.GetRaceInGrave

## Signature

```lua
Card.GetRaceInGrave(Card c, [int reasonPlayer]) -> int
```

## Description

Returns the Race c is treated as having in the GY for player, defaulting to the current reason player.

## Parameters

- `c` `Card`
- `reasonPlayer` `int` optional

## Returns

- `int`

## Source

- [`libcard.cpp:3493`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3493)
- [`Define/def.lua:398`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L398)

## Used By

[Explore 1 Standard card script referencing `Card.GetRaceInGrave`](/tools/script-explorer?format=standard&mode=code&q=Card.GetRaceInGrave).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Transmodify | `5288597` | [Scripts/c5288597.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c5288597.lua) | 1 |

## Script Examples

### Transmodify (`5288597`)

Source: [Scripts/c5288597.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c5288597.lua)

```lua
function c5288597.cfilter(c,e,tp)
	local lv=c:GetOriginalLevel()
	local rc=c:GetRaceInGrave()
	local att=c:GetAttributeInGrave()
	return bit.band(c:GetOriginalType(),TYPE_MONSTER)~=0 and lv>0 and c:IsFaceup() and c:IsAbleToGraveAsCost()
```
