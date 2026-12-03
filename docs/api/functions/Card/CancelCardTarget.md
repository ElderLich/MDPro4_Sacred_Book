# Card.CancelCardTarget

## Signature

```lua
Card.CancelCardTarget(Card c, Card target) -> void
```

## Description

Removes target from c's persistent card-target relation list.

## Parameters

- `c` `Card`
- `target` `Card`

## Source

- [`libcard.cpp:3599`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3599)
- [`Define/def.lua:1015`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1015)

## Used By

[Explore 3 Standard card scripts referencing `Card.CancelCardTarget`](/tools/script-explorer?format=standard&mode=code&q=Card.CancelCardTarget).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Trickstar Light Arena | `63492244` | [Scripts/c63492244.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c63492244.lua) | 1 |
| Trickstar Light Stage | `35371948` | [Scripts/c35371948.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c35371948.lua) | 1 |
| Goblin Freefall Squad | `85123771` | [Scripts/c85123771.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c85123771.lua) | 1 |

## Script Examples

### Trickstar Light Arena (`63492244`)

Source: [Scripts/c63492244.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c63492244.lua)

```lua
	local c=e:GetHandler()
	local tc=eg:GetFirst()
	c:CancelCardTarget(tc)
	tc:ResetFlagEffect(63492244)
	local te=e:GetLabelObject()
```

### Trickstar Light Stage (`35371948`)

Source: [Scripts/c35371948.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c35371948.lua)

```lua
	local c=e:GetHandler()
	local tc=eg:GetFirst()
	c:CancelCardTarget(tc)
	tc:ResetFlagEffect(35371948)
	local te=e:GetLabelObject()
```

### Goblin Freefall Squad (`85123771`)

Source: [Scripts/c85123771.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c85123771.lua)

```lua
	local c=e:GetHandler()
	local tc=c:GetFirstCardTarget()
	Card.CancelCardTarget(c,tc)
end
	--to hand
```
