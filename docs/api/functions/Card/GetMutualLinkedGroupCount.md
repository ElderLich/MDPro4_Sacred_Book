# Card.GetMutualLinkedGroupCount

## Signature

```lua
Card.GetMutualLinkedGroupCount(Card c) -> int
```

## Description

Returns the number of cards mutually linked with c.

## Parameters

- `c` `Card`

## Returns

- `int`

## Source

- [`libcard.cpp:3477`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3477)
- [`Define/def.lua:298`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L298)

## Guided Examples

Learn how to use this function in context:

- [Link Procedure Guide](/learn/link-procedure)

## Used By

[Explore 16 Standard card scripts referencing `Card.GetMutualLinkedGroupCount`](/tools/script-explorer?format=standard&mode=code&q=Card.GetMutualLinkedGroupCount).

::: details Browse 16 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Worldsea Dragon Zealantis | `45112597` | [Scripts/c45112597.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c45112597.lua) | 1 |
| Knightmare Unicorn | `38342335` | [Scripts/c38342335.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c38342335.lua) | 2 |
| V-LAN Hydra | `13536606` | [Scripts/c13536606.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c13536606.lua) | 1 |
| G Golem Invalid Dolmen | `24151924` | [Scripts/c24151924.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c24151924.lua) | 2 |
| Firewall Dragon | `5043010` | [Scripts/c5043010.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c5043010.lua) | 1 |
| Knightmare Cerberus | `75452921` | [Scripts/c75452921.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c75452921.lua) | 2 |
| Knightmare Phoenix | `2857636` | [Scripts/c2857636.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c2857636.lua) | 2 |
| Knightmare Goblin | `39064822` | [Scripts/c39064822.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c39064822.lua) | 2 |
| Knightmare Mermaid | `3679218` | [Scripts/c3679218.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c3679218.lua) | 2 |
| Tri-Gate Wizard | `32617464` | [Scripts/c32617464.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c32617464.lua) | 2 |
| Appliancer Laundry Dragon | `77102944` | [Scripts/c77102944.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c77102944.lua) | 2 |
| Binary Blader | `80088625` | [Scripts/c80088625.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c80088625.lua) | 2 |
| Appliancer Propelion | `81769387` | [Scripts/c81769387.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c81769387.lua) | 2 |
| World Legacy's Nightmare | `25163979` | [Scripts/c25163979.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c25163979.lua) | 1 |
| World Legacy Struggle | `58374719` | [Scripts/c58374719.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c58374719.lua) | 1 |
| World Legacy's Sorrow | `85763457` | [Scripts/c85763457.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c85763457.lua) | 1 |

:::

## Script Examples

### Worldsea Dragon Zealantis (`45112597`)

Source: [Scripts/c45112597.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c45112597.lua)

```lua
end
function c45112597.filter(c)
	return c:GetMutualLinkedGroupCount()>0
end
function c45112597.destg(e,tp,eg,ep,ev,re,r,rp,chk)
```

### Knightmare Unicorn (`38342335`)

Source: [Scripts/c38342335.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c38342335.lua)

```lua
	local g=Duel.SelectTarget(tp,Card.IsAbleToDeck,tp,LOCATION_ONFIELD,LOCATION_ONFIELD,1,1,nil)
	Duel.SetOperationInfo(0,CATEGORY_TODECK,g,1,0,0)
	if e:GetHandler():GetMutualLinkedGroupCount()>0 then
		e:SetCategory(CATEGORY_TODECK+CATEGORY_DRAW)
		e:SetLabel(1)
```

### V-LAN Hydra (`13536606`)

Source: [Scripts/c13536606.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c13536606.lua)

```lua
end
function c13536606.atkval(e,c)
	return c:GetMutualLinkedGroupCount()*300
end
function c13536606.rfilter(c,tp,g)
```
