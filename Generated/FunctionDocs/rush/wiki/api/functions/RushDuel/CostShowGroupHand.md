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
