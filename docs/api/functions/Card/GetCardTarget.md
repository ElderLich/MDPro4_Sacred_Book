# Card.GetCardTarget

## Signature

```lua
Card.GetCardTarget(Card c) -> Group
```

## Description

Returns a Group containing all persistent card targets currently recorded on c.

## Parameters

- `c` `Card`

## Returns

- `Group`

## Source

- [`libcard.cpp:3595`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3595)
- [`Define/def.lua:994`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L994)

## Used By

[Explore 15 Standard card scripts referencing `Card.GetCardTarget`](/tools/script-explorer?format=standard&mode=code&q=Card.GetCardTarget).

::: details Browse 15 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Dark General Freed | `70676581` | [Scripts/c70676581.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c70676581.lua) | 1 |
| Miracle Fertilizer | `44887817` | [Scripts/c44887817.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c44887817.lua) | 1 |
| Freed the Matchless General | `49681811` | [Scripts/c49681811.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c49681811.lua) | 1 |
| Number 66: Master Key Beetle | `76067258` | [Scripts/c76067258.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c76067258.lua) | 2 |
| Ancient Gear Engineer | `1953925` | [Scripts/c1953925.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c1953925.lua) | 1 |
| Doom Shaman | `94944637` | [Scripts/c94944637.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c94944637.lua) | 1 |
| Il Blud | `70595331` | [Scripts/c70595331.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c70595331.lua) | 1 |
| Ryu Senshi | `49868263` | [Scripts/c49868263.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c49868263.lua) | 1 |
| Rod of Silence - Kay'est | `95515060` | [Scripts/c95515060.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c95515060.lua) | 1 |
| Tyrant Dragon | `94568601` | [Scripts/c94568601.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c94568601.lua) | 1 |
| Widespread Dud | `42167046` | [Scripts/c42167046.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c42167046.lua) | 2 |
| Arcana Force 0 - The Fool | `62892347` | [Scripts/c62892347.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c62892347.lua) | 2 |
| Obsidian Dragon | `90464188` | [Scripts/c90464188.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c90464188.lua) | 1 |
| Frontier Wiseman | `38742075` | [Scripts/c38742075.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c38742075.lua) | 1 |
| Fiend Skull Dragon | `66235877` | [Scripts/c66235877.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c66235877.lua) | 1 |

:::

## Script Examples

### Dark General Freed (`70676581`)

Source: [Scripts/c70676581.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c70676581.lua)

```lua
function c70676581.distg(e,c)
	if c:GetCardTargetCount()==0 or not c:IsType(TYPE_SPELL) then return false end
	return c:GetCardTarget():IsExists(c70676581.disfilter,1,nil,e:GetHandlerPlayer())
end
function c70676581.disfilter(c,tp)
```

### Miracle Fertilizer (`44887817`)

Source: [Scripts/c44887817.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c44887817.lua)

```lua
	local c=e:GetHandler()
	if c:GetCardTargetCount()==0 then return false end
	return c:GetCardTarget():IsExists(c44887817.dfilter,1,nil,eg)
end
function c44887817.desop(e,tp,eg,ep,ev,re,r,rp)
```

### Freed the Matchless General (`49681811`)

Source: [Scripts/c49681811.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c49681811.lua)

```lua
function c49681811.distg(e,c)
	if not c:IsType(TYPE_SPELL) or c:GetCardTargetCount()==0 then return false end
	return c:GetCardTarget():IsContains(e:GetHandler())
end
function c49681811.disop(e,tp,eg,ep,ev,re,r,rp)
```
