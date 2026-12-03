# Card.IsCanHaveCounter

## Signature

```lua
Card.IsCanHaveCounter(Card c, int countertype) -> bool
```

## Description

Checks whether c can hold counters of countertype.

## Parameters

- `c` `Card`
- `countertype` `int`

## Returns

- `bool`

## Source

- [`libcard.cpp:3695`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3695)
- [`Define/def.lua:1669`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1669)

## Guided Examples

Learn how to use this function in context:

- [Counters](/learn/counters)

## Used By

[Explore 10 Standard card scripts referencing `Card.IsCanHaveCounter`](/tools/script-explorer?format=standard&mode=code&q=Card.IsCanHaveCounter).

::: details Browse 10 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Endymion, the Mighty Master of Magic | `3611830` | [Scripts/c3611830.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c3611830.lua) | 1 |
| Reflection of Endymion | `39000945` | [Scripts/c39000945.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c39000945.lua) | 1 |
| Magister of Endymion | `66104644` | [Scripts/c66104644.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c66104644.lua) | 2 |
| Servant of Endymion | `92559258` | [Scripts/c92559258.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c92559258.lua) | 1 |
| Mythical Beast Medusa | `54965929` | [Scripts/c54965929.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c54965929.lua) | 1 |
| Mythical Institution | `94599451` | [Scripts/c94599451.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c94599451.lua) | 2 |
| Summer | `97254001` | [Scripts/c97254001.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c97254001.lua) | 1 |
| Autumn | `6771402` | [Scripts/c6771402.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c6771402.lua) | 1 |
| Spring | `60600821` | [Scripts/c60600821.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c60600821.lua) | 1 |
| Mythical Bestiary | `38325384` | [Scripts/c38325384.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c38325384.lua) | 1 |

:::

## Script Examples

### Endymion, the Mighty Master of Magic (`3611830`)

Source: [Scripts/c3611830.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c3611830.lua)

```lua
end
function c3611830.cfilter(c)
	return c:IsCanHaveCounter(0x1)
end
function c3611830.destg(e,tp,eg,ep,ev,re,r,rp,chk)
```

### Reflection of Endymion (`39000945`)

Source: [Scripts/c39000945.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c39000945.lua)

```lua
end
function c39000945.spfilter(c,e,tp)
	return c:IsCanHaveCounter(0x1) and Duel.IsCanAddCounter(tp,0x1,1,c) and c:IsCanBeSpecialSummoned(e,0,tp,false,false)
end
function c39000945.sptg(e,tp,eg,ep,ev,re,r,rp,chk)
```

### Magister of Endymion (`66104644`)

Source: [Scripts/c66104644.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c66104644.lua)

```lua
end
function c66104644.spfilter(c,e,tp)
	return c:IsFaceup() and c:IsCanHaveCounter(0x1) and Duel.IsCanAddCounter(tp,0x1,1,c)
		and c:IsCanBeSpecialSummoned(e,0,tp,false,false) and Duel.GetLocationCountFromEx(tp,tp,nil,c)>0
end
```
