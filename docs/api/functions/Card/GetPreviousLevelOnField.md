# Card.GetPreviousLevelOnField

## Signature

```lua
Card.GetPreviousLevelOnField(Card c) -> int
```

## Description

Returns the Level value c had while it was previously on the field.

## Parameters

- `c` `Card`

## Returns

- `int`

## Source

- [`libcard.cpp:3503`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3503)
- [`Define/def.lua:444`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L444)

## Used By

[Explore 4 Standard card scripts referencing `Card.GetPreviousLevelOnField`](/tools/script-explorer?format=standard&mode=code&q=Card.GetPreviousLevelOnField).

::: details Browse 4 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Seven Stars Slash - Army Annihilator Hagun | `65114115` | [Scripts/c65114115.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c65114115.lua) | 1 |
| Imperial Princess Quinquery | `29510428` | [Scripts/c29510428.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c29510428.lua) | 1 |
| The World Legacy | `92562411` | [Scripts/c92562411.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c92562411.lua) | 1 |
| Revival Rose | `12469386` | [Scripts/c12469386.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c12469386.lua) | 1 |

:::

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

### Imperial Princess Quinquery (`29510428`)

Source: [Scripts/c29510428.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c29510428.lua)

```lua
function s.cfilter(c,tp)
	return c:IsPreviousPosition(POS_FACEUP) and c:IsPreviousControler(tp) and c:IsPreviousLocation(LOCATION_MZONE)
		and c:GetPreviousLevelOnField()==5 and (c:IsReason(REASON_BATTLE) or c:IsReason(REASON_EFFECT) and c:GetReasonPlayer()==1-tp)
end
function s.spcon(e,tp,eg,ep,ev,re,r,rp)
```

### The World Legacy (`92562411`)

Source: [Scripts/c92562411.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c92562411.lua)

```lua
end
function c92562411.ctfilter(c)
	return c:IsPreviousLocation(LOCATION_MZONE) and c:IsPreviousPosition(POS_FACEUP) and c:GetPreviousLevelOnField()>=5
end
function c92562411.ctop(e,tp,eg,ep,ev,re,r,rp)
```
