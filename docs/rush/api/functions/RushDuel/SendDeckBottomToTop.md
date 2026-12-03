# RushDuel.SendDeckBottomToTop

Alias: `RD.SendDeckBottomToTop`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SendDeckBottomToTop(player, count)
```

## Description

Moves the lowest-sequence card in player's Deck to the top count times, looking up the current bottom card on each move.

### Upstream source comment

```text
将玩家卡组最下面的N张卡移到卡组最上面
```


## Source

[`Rush/Utilities/RDFunction.lua:145`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFunction.lua#L145)

```lua
function RushDuel.SendDeckBottomToTop(player, count)
    local g = Duel.GetFieldGroup(player, LOCATION_DECK, 0)
    for i = 1, count do
        Duel.MoveSequence(g:GetMinGroup(Card.GetSequence):GetFirst(), 0)
    end
end
```

## Used By

[Explore 4 Rush card scripts referencing `RushDuel.SendDeckBottomToTop`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.SendDeckBottomToTop).

::: details Browse 4 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Card 120312001 | `120312001` | [Rush/Scripts/c120312001.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120312001.lua) | 1 |
| Extra! Extra! Hot Off the Press | `120304049` | [Rush/Scripts/c120304049.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120304049.lua) | 1 |
| Hot Off the Press | `120199048` | [Rush/Scripts/c120199048.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120199048.lua) | 1 |
| Searching Union | `120305012` | [Rush/Scripts/c120305012.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120305012.lua) | 1 |

:::

## Script Examples

### Card 120312001 (`120312001`)

Source: [Rush/Scripts/c120312001.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120312001.lua)

```lua
function cm.activate(e,tp,eg,ep,ev,re,r,rp)
	if Duel.GetFieldGroupCount(tp,LOCATION_DECK,0)<3 then return end
	RD.SendDeckBottomToTop(tp,3)
	local sg=RD.RevealDeckTopAndCanSelect(tp,3,aux.Stringid(m,1),HINTMSG_TOGRAVE,cm.filter,1,1)
	local tc=nil
```

### Extra! Extra! Hot Off the Press (`120304049`)

Source: [Rush/Scripts/c120304049.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120304049.lua)

```lua
function cm.activate(e,tp,eg,ep,ev,re,r,rp)
	if Duel.GetFieldGroupCount(tp,0,LOCATION_DECK)<3 then return end
	RD.SendDeckBottomToTop(1-tp,3)
	Duel.ConfirmDecktop(1-tp,3)
	local g=Duel.GetDecktopGroup(1-tp,3)
```

### Hot Off the Press (`120199048`)

Source: [Rush/Scripts/c120199048.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120199048.lua)

```lua
function cm.activate(e,tp,eg,ep,ev,re,r,rp)
	if Duel.GetFieldGroupCount(tp,0,LOCATION_DECK)<5 then return end
	RD.SendDeckBottomToTop(1-tp,5)
	Duel.ConfirmDecktop(1-tp,5)
	local dam=Duel.GetDecktopGroup(1-tp,5):FilterCount(cm.filter,nil)*400
```
