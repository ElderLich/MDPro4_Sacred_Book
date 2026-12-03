# RushDuel.CostSendSelfToDeckTop

Alias: `RD.CostSendSelfToDeckTop`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendSelfToDeckTop()
```

## Description

Returns a cost callback that checks the handler's Deck-return eligibility and sends it to the top with REASON_COST. The ordering helper also includes the pieces of a Maximum Mode handler.

### Upstream source comment

```text
代价: 让自己场上表侧表示的这张卡回到卡组上面
```


## Source

[`Rush/Utilities/RDCost.lua:359`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L359)

```lua
function RushDuel.CostSendSelfToDeckTop()
    return function(e, tp, eg, ep, ev, re, r, rp, chk)
        if chk == 0 then
            return e:GetHandler():IsAbleToDeckAsCost()
        end
        RushDuel.SendToDeckSort(e:GetHandler(), SEQ_DECKTOP, REASON_COST, tp)
        return true
    end
end
```

## Used By

The Rush card-script index contains no direct reference to `RushDuel.CostSendSelfToDeckTop`.
