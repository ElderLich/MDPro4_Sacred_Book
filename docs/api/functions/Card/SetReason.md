# Card.SetReason

## Signature

```lua
Card.SetReason(Card c, int reason) -> void
```

## Description

Sets c's current reason bitmask to reason.

## Parameters

- `c` `Card`
- `reason` `int`

## Source

- [`libcard.cpp:3513`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3513)
- [`Define/def.lua:494`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L494)

## Used By

[Explore 1 Standard card script referencing `Card.SetReason`](/tools/script-explorer?format=standard&mode=code&q=Card.SetReason).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Future Fusion | `77565204` | [Scripts/c77565204.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c77565204.lua) | 1 |

## Script Examples

### Future Fusion (`77565204`)

Source: [Scripts/c77565204.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c77565204.lua)

```lua
	for mc in aux.Next(mat) do
		if mc:GetFlagEffect(77565204)>0 then
			mc:SetReason(REASON_EFFECT+REASON_FUSION+REASON_MATERIAL)
		end
	end
```
