# Card.IsHasLevel

## Signature

```lua
Card.IsHasLevel(Card c) -> bool
```

## Description

Checks whether c has a Level.

## Parameters

- `c` `Card`

## Returns

- `bool`

## Source

- [`libcard.cpp:3680`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3680)
- [`Define/def.lua:1561`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1561)

## Used By

[Explore 2 Standard card scripts referencing `Card.IsHasLevel`](/tools/script-explorer?format=standard&mode=code&q=Card.IsHasLevel).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Returned of the Tistina | `24892828` | [Scripts/c24892828.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c24892828.lua) | 1 |
| Void Expansion | `34822850` | [Scripts/c34822850.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c34822850.lua) | 1 |

## Script Examples

### Returned of the Tistina (`24892828`)

Source: [Scripts/c24892828.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c24892828.lua)

```lua
end
function s.filter(c,code)
	return c:IsFaceup() and c:IsSetCard(0x1a4) and c:IsHasLevel() and not c:IsCode(code)
end
function s.sptg(e,tp,eg,ep,ev,re,r,rp,chk,chkc)
```

### Void Expansion (`34822850`)

Source: [Scripts/c34822850.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c34822850.lua)

```lua
function c34822850.atlimit(e,c)
	return c:IsFaceup() and c:IsSetCard(0xbb)
		and (not c:IsHasLevel() or Duel.IsExistingMatchingCard(c34822850.filter,c:GetControler(),LOCATION_MZONE,0,1,nil,c:GetLevel()))
end
function c34822850.tglimit(e,c)
```
