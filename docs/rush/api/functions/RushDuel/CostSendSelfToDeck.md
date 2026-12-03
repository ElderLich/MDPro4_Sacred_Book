# RushDuel.CostSendSelfToDeck

Alias: `RD.CostSendSelfToDeck`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendSelfToDeck()
```

## Description

Returns a cost callback that checks the handler with IsAbleToDeckAsCost and pays by returning it with the shuffle sequence and REASON_COST.

### Upstream source comment

```text
代价: 让自己场上表侧表示的这张卡回到卡组
```


## Source

[`Rush/Utilities/RDCost.lua:349`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L349)

```lua
function RushDuel.CostSendSelfToDeck()
    return function(e, tp, eg, ep, ev, re, r, rp, chk)
        if chk == 0 then
            return e:GetHandler():IsAbleToDeckAsCost()
        end
        RushDuel.SendToDeckSort(e:GetHandler(), SEQ_DECKSHUFFLE, REASON_COST, tp)
        return true
    end
end
```

## Used By

The Rush card-script index contains no direct reference to `RushDuel.CostSendSelfToDeck`.
