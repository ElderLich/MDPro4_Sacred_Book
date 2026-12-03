# Card.GetBattledGroup

## Signature

```lua
Card.GetBattledGroup(Card c) -> Group
```

## Description

Returns the Group of cards that c has battled.

## Parameters

- `c` `Card`

## Returns

- `Group`

## Source

- [`libcard.cpp:3590`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3590)
- [`Define/def.lua:967`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L967)

## Used By

[Explore 1 Standard card script referencing `Card.GetBattledGroup`](/tools/script-explorer?format=standard&mode=code&q=Card.GetBattledGroup).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Reptilianne Naga | `79491903` | [Scripts/c79491903.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c79491903.lua) | 1 |

## Script Examples

### Reptilianne Naga (`79491903`)

Source: [Scripts/c79491903.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c79491903.lua)

```lua
end
function c79491903.filter(c,bc)
	return c:IsFaceup() and c:GetBattledGroup():IsContains(bc)
end
function c79491903.atktg(e,tp,eg,ep,ev,re,r,rp,chk)
```
