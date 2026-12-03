# Effect.GetFieldID

## Signature

```lua
Effect.GetFieldID(Effect e) -> int
```

## Description

Returns e's internal field ID.

## Parameters

- `e` `Effect` - Effect whose internal field ID is returned.

## Returns

- `int` - Internal effect ID stored in e.

## Source

- [`libeffect.cpp:614`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libeffect.cpp#L614)
- [`Define/def.lua:3552`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3552)

## Used By

Shared method names are attributed using the namespace or evidence of the receiver's type in the Lua source. [Search all uses of `GetFieldID`, including unresolved receivers](/tools/script-explorer?format=standard&mode=code&q=GetFieldID).

[Explore 1 Standard card script referencing `Effect.GetFieldID`](/tools/script-explorer?format=standard&mode=code&q=Effect.GetFieldID).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Prohibition | `43711255` | [Scripts/c43711255.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c43711255.lua) | 1 |

## Script Examples

### Prohibition (`43711255`)

Source: [Scripts/c43711255.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c43711255.lua)

```lua
function c43711255.bantg(e,c)
	local fcode=e:GetLabel()
	return c:IsOriginalCodeRule(fcode) and (not c:IsOnField() or c:GetRealFieldID()>e:GetFieldID())
end
function c43711255.target(e,tp,eg,ep,ev,re,r,rp,chk)
```
