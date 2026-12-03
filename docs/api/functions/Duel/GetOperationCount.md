# Duel.GetOperationCount

## Signature

```lua
Duel.GetOperationCount(int chainc) -> int
```

## Description

Returns the number of operation categories recorded for chainc.

## Parameters

- `chainc` `int`

## Returns

- `int`

## Source

- [`libduel.cpp:5014`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5014)
- [`Define/def.lua:3089`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3089)

## Used By

[Explore 1 Standard card script referencing `Duel.GetOperationCount`](/tools/script-explorer?format=standard&mode=code&q=Duel.GetOperationCount).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Muko | `80863132` | [Scripts/c80863132.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c80863132.lua) | 1 |

## Script Examples

### Muko (`80863132`)

Source: [Scripts/c80863132.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c80863132.lua)

```lua
function c80863132.condition(e,tp,eg,ep,ev,re,r,rp)
	if not re:IsHasProperty(EFFECT_FLAG_PLAYER_TARGET) then return false end
	if Duel.GetOperationCount(ev)~=1 then return false end
	local ex,cg,cc,cp,cv=Duel.GetOperationInfo(ev,CATEGORY_DRAW)
	return ex and cv>0
```
