# RushDuel.CostSendSelfToExtra

Alias: `RD.CostSendSelfToExtra`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendSelfToExtra()
```

## Description

Builds a cost callback for a handler eligible to return to the Extra Deck as a cost. Payment passes the handler and any Maximum components to Duel.SendtoDeck with REASON_COST.

### Upstream source comment

```text
代价: 让自己场上表侧表示的这张卡回到额外卡组
```


## Source

[`Rush/Utilities/RDCost.lua:379`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L379)

```lua
function RushDuel.CostSendSelfToExtra()
    return function(e, tp, eg, ep, ev, re, r, rp, chk)
        if chk == 0 then
            return e:GetHandler():IsAbleToExtraAsCost()
        end
        Duel.SendtoDeck(RushDuel.ToMaximunGroup(e:GetHandler()), nil, SEQ_DECKSHUFFLE, REASON_COST)
        return true
    end
end
```
