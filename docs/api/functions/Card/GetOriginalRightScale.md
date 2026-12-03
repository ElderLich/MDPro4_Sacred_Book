# Card.GetOriginalRightScale

## Signature

```lua
Card.GetOriginalRightScale(Card c) -> int
```

## Description

Returns c's printed right Pendulum Scale.

## Parameters

- `c` `Card`

## Returns

- `int`

## Source

- [`libcard.cpp:3470`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3470)
- [`Define/def.lua:261`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L261)

## Guided Examples

Learn how to use this function in context:

- [Pendulum Procedure Guide](/learn/pendulum-procedure)

## Used By

[Explore 1 Standard card script referencing `Card.GetOriginalRightScale`](/tools/script-explorer?format=standard&mode=code&q=Card.GetOriginalRightScale).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Wisdom-Eye Magician | `72714461` | [Scripts/c72714461.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c72714461.lua) | 1 |

## Script Examples

### Wisdom-Eye Magician (`72714461`)

Source: [Scripts/c72714461.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c72714461.lua)

```lua
		local e2=e1:Clone()
		e2:SetCode(EFFECT_CHANGE_RSCALE)
		e2:SetValue(tc:GetOriginalRightScale())
		tc:RegisterEffect(e2)
	end
```
