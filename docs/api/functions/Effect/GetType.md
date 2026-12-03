# Effect.GetType

## Signature

```lua
Effect.GetType(Effect e) -> int
```

## Description

Returns e's effect type mask, such as EFFECT_TYPE_SINGLE, EFFECT_TYPE_FIELD, or EFFECT_TYPE_TRIGGER_O.

## Parameters

- `e` `Effect`

## Returns

- `int`

## Source

- [`libeffect.cpp:636`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libeffect.cpp#L636)
- [`Define/def.lua:3683`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3683)

## Used By

Shared method names are attributed using the namespace or evidence of the receiver's type in the Lua source. [Search all uses of `GetType`, including unresolved receivers](/tools/script-explorer?format=standard&mode=code&q=GetType).

[Explore 1 Standard card script referencing `Effect.GetType`](/tools/script-explorer?format=standard&mode=code&q=Effect.GetType).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Transaction Rollback | `6351147` | [Scripts/c6351147.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c6351147.lua) | 1 |

## Script Examples

### Transaction Rollback (`6351147`)

Source: [Scripts/c6351147.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c6351147.lua)

```lua
	end
	local loc1,loc2=0,LOCATION_GRAVE
	if e:GetType()&EFFECT_TYPE_QUICK_O>0 then loc1,loc2=LOCATION_GRAVE,0 end
	if chk==0 then return Duel.IsExistingTarget(s.filter,tp,loc1,loc2,1,nil) end
	e:SetProperty(EFFECT_FLAG_CARD_TARGET)
```
