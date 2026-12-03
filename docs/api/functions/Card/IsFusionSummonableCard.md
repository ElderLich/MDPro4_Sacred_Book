# Card.IsFusionSummonableCard

## Signature

```lua
Card.IsFusionSummonableCard(Card c, [int sum_type]) -> bool
```

## Description

Checks whether c can be Fusion Summoned as a Fusion Monster for summon type sum_type, defaulting to 0.

## Parameters

- `c` `Card`
- `sum_type` `int` optional

## Returns

- `bool`

## Source

- [`libcard.cpp:3632`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3632)
- [`Define/def.lua:1253`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1253)

## Used By

[Explore 1 Standard card script referencing `Card.IsFusionSummonableCard`](/tools/script-explorer?format=standard&mode=code&q=Card.IsFusionSummonableCard).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Future Fusion | `77565204` | [Scripts/c77565204.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c77565204.lua) | 1 |

## Script Examples

### Future Fusion (`77565204`)

Source: [Scripts/c77565204.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c77565204.lua)

```lua
end
function c77565204.filter2(c,m)
	return c:IsFusionSummonableCard() and c:CheckFusionMaterial(m)
end
function c77565204.tgop(e,tp,eg,ep,ev,re,r,rp)
```
