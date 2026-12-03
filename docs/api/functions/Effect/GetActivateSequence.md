# Effect.GetActivateSequence

## Signature

```lua
Effect.GetActivateSequence(Effect e) -> int
```

## Description

Returns the sequence where e was activated.

## Parameters

- `e` `Effect`

## Returns

- `int`

## Source

- [`libeffect.cpp:662`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libeffect.cpp#L662)
- [`Define/def.lua:3826`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3826)

## Used By

[Explore 1 Standard card script referencing `Effect.GetActivateSequence`](/tools/script-explorer?format=standard&mode=code&q=Effect.GetActivateSequence).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Storm Cipher | `89571015` | [Scripts/c89571015.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c89571015.lua) | 1 |

## Script Examples

### Storm Cipher (`89571015`)

Source: [Scripts/c89571015.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c89571015.lua)

```lua
end
function c89571015.immval(e,te)
	return te:IsActivated() and te:GetActivateLocation()==LOCATION_MZONE and te:GetActivateSequence()>4
end
```
