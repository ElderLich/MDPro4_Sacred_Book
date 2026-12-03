# Card.GetOriginalLeftScale

## Signature

```lua
Card.GetOriginalLeftScale(Card c) -> int
```

## Description

Returns c's printed left Pendulum Scale.

## Parameters

- `c` `Card`

## Returns

- `int`

## Source

- [`libcard.cpp:3468`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3468)
- [`Define/def.lua:251`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L251)

## Guided Examples

Learn how to use this function in context:

- [Pendulum Procedure Guide](/learn/pendulum-procedure)

## Used By

[Explore 1 Standard card script referencing `Card.GetOriginalLeftScale`](/tools/script-explorer?format=standard&mode=code&q=Card.GetOriginalLeftScale).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Wisdom-Eye Magician | `72714461` | [Scripts/c72714461.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c72714461.lua) | 2 |

## Script Examples

### Wisdom-Eye Magician (`72714461`)

Source: [Scripts/c72714461.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c72714461.lua)

```lua
end
function c72714461.scfilter(c)
	return c:GetLeftScale()~=c:GetOriginalLeftScale()
end
function c72714461.sctg(e,tp,eg,ep,ev,re,r,rp,chk,chkc)
```
