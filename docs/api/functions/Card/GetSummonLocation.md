# Card.GetSummonLocation

## Signature

```lua
Card.GetSummonLocation(Card c) -> int
```

## Description

Returns the location c was Summoned from, decoded from its summon information.

## Parameters

- `c` `Card`

## Returns

- `int`

## Source

- [`libcard.cpp:3526`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3526)
- [`Define/def.lua:584`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L584)

## Used By

[Explore 2 Standard card scripts referencing `Card.GetSummonLocation`](/tools/script-explorer?format=standard&mode=code&q=Card.GetSummonLocation).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Ursarctic Septentrion | `53087962` | [Scripts/c53087962.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c53087962.lua) | 1 |
| Psychic Eraser Laser | `9322133` | [Scripts/c9322133.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c9322133.lua) | 1 |

## Script Examples

### Ursarctic Septentrion (`53087962`)

Source: [Scripts/c53087962.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c53087962.lua)

```lua
end
function c53087962.distg(e,c)
	return c:GetSummonLocation()==LOCATION_EXTRA and c:IsLevel(0)
end
function c53087962.thcon(e,tp,eg,ep,ev,re,r,rp)
```

### Psychic Eraser Laser (`9322133`)

Source: [Scripts/c9322133.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c9322133.lua)

```lua
end
function c9322133.filter(c)
	return c:GetSummonLocation()==LOCATION_EXTRA and c:IsAbleToGrave()
end
function c9322133.target(e,tp,eg,ep,ev,re,r,rp,chk)
```
