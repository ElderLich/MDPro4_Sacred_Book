# RushDuel.CostShowHand

Alias: `RD.CostShowHand`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostShowHand(filter, min, max, set_label, set_object)
```

## Description

Builds a reveal cost that excludes the effect handler from the player's hand. After a selection it runs the optional label callbacks, confirms the chosen cards to the opponent, then shuffles the hand.

### Upstream source comment

```text
代价: 把手卡给对方观看
```


## Source

[`Rush/Utilities/RDCost.lua:206`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L206)

```lua
function RushDuel.CostShowHand(filter, min, max, set_label, set_object)
    return RushDuel._private_cost_select_match(HINTMSG_CONFIRM, filter, LOCATION_HAND, 0, min, max, true,
        function(g, e, tp, eg, ep, ev, re, r, rp)
            RushDuel.SetLabelAndObject(e, g, set_label, set_object)
            Duel.ConfirmCards(1 - tp, g)
            Duel.ShuffleHand(tp)
        end)
end
```
