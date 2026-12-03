# Card.GetPreviousRankOnField

## Signature

```lua
Card.GetPreviousRankOnField(Card c) -> int
```

## Description

Returns the Rank value c had while it was previously on the field.

## Parameters

- `c` `Card`

## Returns

- `int`

## Source

- [`libcard.cpp:3504`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3504)
- [`Define/def.lua:449`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L449)

## Used By

[Explore 1 Standard card script referencing `Card.GetPreviousRankOnField`](/tools/script-explorer?format=standard&mode=code&q=Card.GetPreviousRankOnField).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Seven Stars Slash - Army Annihilator Hagun | `65114115` | [Scripts/c65114115.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c65114115.lua) | 1 |

## Script Examples

### Seven Stars Slash - Army Annihilator Hagun (`65114115`)

Source: [Scripts/c65114115.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c65114115.lua)

```lua
end
function s.thcfilter(c,tp)
	return (c:GetPreviousLevelOnField()>=8 or c:GetPreviousRankOnField()>=8) and c:IsPreviousControler(1-tp)
end
function s.thcon2(e,tp,eg,ep,ev,re,r,rp)
```
