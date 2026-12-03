# Effect.IsHasRange

## Signature

```lua
Effect.IsHasRange(Effect e, int range) -> bool
```

## Description

Checks whether the effect includes range.

## Parameters

- `e` `Effect`
- `range` `int`

## Returns

- `bool`

## Source

- [`libeffect.cpp:656`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libeffect.cpp#L656)
- [`Define/def.lua:3792`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3792)

## Used By

[Explore 1 Standard card script referencing `Effect.IsHasRange`](/tools/script-explorer?format=standard&mode=code&q=Effect.IsHasRange).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Liberator Eto | `24643913` | [Scripts/c24643913.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c24643913.lua) | 1 |

## Script Examples

### Liberator Eto (`24643913`)

Source: [Scripts/c24643913.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c24643913.lua)

```lua
end
function s.quick_filter(e)
	return (e:GetCode()==EVENT_CHAINING or e:GetCode()==EVENT_BECOME_TARGET) and e:IsHasType(EFFECT_TYPE_QUICK_O+EFFECT_TYPE_QUICK_F) and e:IsHasRange(LOCATION_HAND+LOCATION_MZONE)
end
function s.cfilter(c)
```
