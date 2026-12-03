# RushDuel.CostShowGroupHand

Alias: `RD.CostShowGroupHand`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostShowGroupHand(filter, check, min, max, set_label, set_object)
```

## Description

Returns a reveal cost that requires a subgroup satisfying check among the player's other hand cards. It stores any requested label data, confirms the cards to the opponent and shuffles the hand.

### Upstream source comment

```text
代价: 把手卡给对方观看 (子卡片组)
```


## Source

[`Rush/Utilities/RDCost.lua:215`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L215)

```lua
function RushDuel.CostShowGroupHand(filter, check, min, max, set_label, set_object)
    return RushDuel._private_cost_select_group(HINTMSG_CONFIRM, filter, check, LOCATION_HAND, 0, min, max, true,
        function(g, e, tp, eg, ep, ev, re, r, rp)
            RushDuel.SetLabelAndObject(e, g, set_label, set_object)
            Duel.ConfirmCards(1 - tp, g)
            Duel.ShuffleHand(tp)
        end)
end
```

## Used By

[Explore 4 Rush card scripts referencing `RushDuel.CostShowGroupHand`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.CostShowGroupHand).

::: details Browse 4 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Spiritualization Training](/examples/rush-cards/120301020) | `120301020` | [Rush/Scripts/c120301020.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120301020.lua) | 1 |
| Animagica Witch | `120257031` | [Rush/Scripts/c120257031.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120257031.lua) | 1 |
| Data Eater | `120261038` | [Rush/Scripts/c120261038.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120261038.lua) | 1 |
| Deep Sea Dragon Bat Eel | `120239041` | [Rush/Scripts/c120239041.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120239041.lua) | 1 |

:::

## Script Examples

### Spiritualization Training (`120301020`)

Source: [Rush/Scripts/c120301020.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120301020.lua)

```lua
	return RD.IsPlayerNoActivateInThisTurn(tp,list[1])
end
cm.cost=RD.CostShowGroupHand(cm.costfilter,cm.costcheck,2,2,function(g)
	return g:GetFirst():GetAttribute()
end)
```

### Animagica Witch (`120257031`)

Source: [Rush/Scripts/c120257031.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120257031.lua)

```lua
	return Duel.IsPlayerCanDraw(tp,g:GetCount())
end
cm.cost=RD.CostShowGroupHand(cm.costfilter,cm.costcheck,1,2,Group.GetCount)
function cm.target(e,tp,eg,ep,ev,re,r,rp,chk)
	if chk==0 then return true end
```

### Data Eater (`120261038`)

Source: [Rush/Scripts/c120261038.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120261038.lua)

```lua
	return c:IsAbleToDeck()
end
cm.cost=RD.CostShowGroupHand(cm.costfilter,cm.costcheck,2,2)
function cm.target(e,tp,eg,ep,ev,re,r,rp,chk)
	if chk==0 then return Duel.IsExistingMatchingCard(cm.tdfilter,tp,0,LOCATION_GRAVE,2,nil) end
```
