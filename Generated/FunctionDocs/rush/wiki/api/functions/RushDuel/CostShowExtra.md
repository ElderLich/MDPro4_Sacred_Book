# RushDuel.CostShowExtra

Alias: `RD.CostShowExtra`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostShowExtra(filter, min, max, set_label, set_object)
```

## Description

Builds a cost that selects matching cards in the player's Extra Deck and shows them to the opponent without moving them. The optional callbacks receive the revealed Group.

### Upstream source comment

```text
代价: 把额外卡组给对方观看
```


## Source

[`Rush/Utilities/RDCost.lua:224`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L224)

```lua
function RushDuel.CostShowExtra(filter, min, max, set_label, set_object)
    return RushDuel._private_cost_select_match(HINTMSG_CONFIRM, filter, LOCATION_EXTRA, 0, min, max, false,
        function(g, e, tp, eg, ep, ev, re, r, rp)
            RushDuel.SetLabelAndObject(e, g, set_label, set_object)
            Duel.ConfirmCards(1 - tp, g)
        end)
end
```
