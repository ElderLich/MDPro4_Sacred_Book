# RushDuel.CostSendSelfToGrave

Alias: `RD.CostSendSelfToGrave`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendSelfToGrave()
```

## Description

Returns a cost callback that checks whether the handler can go to the GY as a cost. On payment it expands a Maximum Mode handler to include its components and sends the group with REASON_COST.

### Upstream source comment

```text
代价: 把自己场上表侧表示的这张卡送去墓地
```


## Source

[`Rush/Utilities/RDCost.lua:289`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L289)

```lua
function RushDuel.CostSendSelfToGrave()
    return function(e, tp, eg, ep, ev, re, r, rp, chk)
        if chk == 0 then
            return e:GetHandler():IsAbleToGraveAsCost()
        end
        Duel.SendtoGrave(RushDuel.ToMaximunGroup(e:GetHandler()), REASON_COST)
        return true
    end
end
```
