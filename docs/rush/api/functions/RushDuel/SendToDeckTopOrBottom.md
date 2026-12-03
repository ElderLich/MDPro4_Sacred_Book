# RushDuel.SendToDeckTopOrBottom

Alias: `RD.SendToDeckTopOrBottom`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SendToDeckTopOrBottom(target, effect, player, reason, top_desc, bottom_desc)
```

## Description

Lets player choose top or bottom placement using the two supplied option descriptions and returns the number moved. Choosing the top also sets that player's pending hand-shuffle flag.

### Upstream source comment

```text
操作: 返回卡组上面或下面 (排序)
```


## Source

[`Rush/Utilities/RDAction.lua:416`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L416)

```lua
function RushDuel.SendToDeckTopOrBottom(target, effect, player, reason, top_desc, bottom_desc)
    local sequence = Duel.SelectOption(player, top_desc, bottom_desc)
    if sequence == 0 then
	    RD.NeedShuffleHand[player + 1] = true
        return RushDuel.SendToDeckTop(target, effect, player, reason)
    else
        return RushDuel.SendToDeckBottom(target, effect, player, reason)
    end
end
```

## Used By

[Explore 5 Rush card scripts referencing `RushDuel.SendToDeckTopOrBottom`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.SendToDeckTopOrBottom).

::: details Browse 5 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Spice Cross Secret Recipe](/examples/rush-cards/120261060) | `120261060` | [Rush/Scripts/c120261060.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120261060.lua) | 1 |
| Piercing Dragon Bunker Strike | `120130022` | [Rush/Scripts/c120130022.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120130022.lua) | 1 |
| Cybersepice Nutmeg | `120261018` | [Rush/Scripts/c120261018.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120261018.lua) | 1 |
| Psyquip da Capo | `120264052` | [Rush/Scripts/c120264052.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120264052.lua) | 1 |
| Spice Cross Mix | `120261055` | [Rush/Scripts/c120261055.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120261055.lua) | 1 |

:::

## Script Examples

### Spice Cross Secret Recipe (`120261060`)

Source: [Rush/Scripts/c120261060.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120261060.lua)

```lua
			RD.CanSelectAndDoAction(aux.Stringid(m,1),HINTMSG_TODECK,aux.NecroValleyFilter(Card.IsAbleToDeck),tp,0,LOCATION_GRAVE,1,1,nil,function(g)
				Duel.BreakEffect()
				RD.SendToDeckTopOrBottom(g,e,tp,REASON_EFFECT,aux.Stringid(m,2),aux.Stringid(m,3))
			end)
		end
```

### Piercing Dragon Bunker Strike (`120130022`)

Source: [Rush/Scripts/c120130022.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120130022.lua)

```lua
	RD.SelectAndDoAction(HINTMSG_TODECK,Card.IsAbleToDeck,p,LOCATION_HAND,0,ct,ct,nil,function(g)
		Duel.BreakEffect()
		RD.SendToDeckTopOrBottom(g,e,p,REASON_EFFECT,aux.Stringid(m,1),aux.Stringid(m,2))
	end)
end
```

### Cybersepice Nutmeg (`120261018`)

Source: [Rush/Scripts/c120261018.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120261018.lua)

```lua
	RD.CanSelectAndDoAction(aux.Stringid(m,2),HINTMSG_TODECK,filter,tp,LOCATION_GRAVE,LOCATION_GRAVE,1,1,nil,function(g)
		Duel.BreakEffect()
		RD.SendToDeckTopOrBottom(g,e,tp,REASON_EFFECT,aux.Stringid(m,3),aux.Stringid(m,4))
	end)
end
```
