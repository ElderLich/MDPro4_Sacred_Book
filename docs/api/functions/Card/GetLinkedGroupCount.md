# Card.GetLinkedGroupCount

## Signature

```lua
Card.GetLinkedGroupCount(Card c) -> int
```

## Description

Returns the number of cards in zones linked by c.

## Parameters

- `c` `Card`

## Returns

- `int`

## Source

- [`libcard.cpp:3474`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3474)
- [`Define/def.lua:282`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L282)

## Guided Examples

Learn how to use this function in context:

- [Link Procedure Guide](/learn/link-procedure)

## Used By

[Explore 12 Standard card scripts referencing `Card.GetLinkedGroupCount`](/tools/script-explorer?format=standard&mode=code&q=Card.GetLinkedGroupCount).

::: details Browse 12 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Gergonne's End | `59490397` | [Scripts/c59490397.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c59490397.lua) | 2 |
| Decode Talker Heatsoul | `61245672` | [Scripts/c61245672.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c61245672.lua) | 1 |
| Decode Destruction | `33062423` | [Scripts/c33062423.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c33062423.lua) | 2 |
| Mekk-Knight Spectrum Supreme | `38502358` | [Scripts/c38502358.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c38502358.lua) | 1 |
| Elphase | `60292055` | [Scripts/c60292055.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c60292055.lua) | 1 |
| Trickstar Bella Madonna | `41302052` | [Scripts/c41302052.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c41302052.lua) | 2 |
| Decode Talker | `1861629` | [Scripts/c1861629.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c1861629.lua) | 1 |
| Decode Talker Extended | `30822527` | [Scripts/c30822527.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c30822527.lua) | 1 |
| Trickstar Black Catbat | `94626871` | [Scripts/c94626871.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c94626871.lua) | 1 |
| Gorgon of Zilofthonia | `12067160` | [Scripts/c12067160.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c12067160.lua) | 1 |
| Gouki The Blade Ogre | `95515058` | [Scripts/c95515058.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c95515058.lua) | 1 |
| Code Talker | `53413628` | [Scripts/c53413628.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c53413628.lua) | 2 |

:::

## Script Examples

### Gergonne's End (`59490397`)

Source: [Scripts/c59490397.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c59490397.lua)

```lua
function c59490397.descon(e,tp,eg,ep,ev,re,r,rp)
	local tc=e:GetHandler():GetEquipTarget()
	return tc and tc:GetLinkedGroupCount()==tc:GetLink()
end
function c59490397.destg(e,tp,eg,ep,ev,re,r,rp,chk)
```

### Decode Talker Heatsoul (`61245672`)

Source: [Scripts/c61245672.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c61245672.lua)

```lua
end
function c61245672.atkval(e,c)
	return c:GetLinkedGroupCount()*500
end
function c61245672.drcost(e,tp,eg,ep,ev,re,r,rp,chk)
```

### Decode Destruction (`33062423`)

Source: [Scripts/c33062423.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c33062423.lua)

```lua
end
function c33062423.filter(c)
	return c:IsFaceup() and c:IsCode(1861629) and c:GetLinkedGroupCount()>0
end
function c33062423.target(e,tp,eg,ep,ev,re,r,rp,chk,chkc)
```
