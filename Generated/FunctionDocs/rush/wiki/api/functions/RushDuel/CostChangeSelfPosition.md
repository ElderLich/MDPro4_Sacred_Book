# RushDuel.CostChangeSelfPosition

Alias: `RD.CostChangeSelfPosition`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostChangeSelfPosition(pos1, pos2)
```

## Description

Returns a cost callback that checks the handler's ability to change position and optional starting mask pos1. Payment uses RD.ChangePosition with pos2, or toggles to the opposite face-up battle position when pos2 is omitted.

### Upstream source comment

```text
代价: 改变自身的表示形式
```


## Source

[`Rush/Utilities/RDCost.lua:515`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L515)

```lua
function RushDuel.CostChangeSelfPosition(pos1, pos2)
    return function(e, tp, eg, ep, ev, re, r, rp, chk)
        local c = e:GetHandler()
        if chk == 0 then
            return (not pos1 or c:IsPosition(pos1)) and RushDuel.IsCanChangePosition(c, e, tp, REASON_COST)
        end
        if pos2 then
            RushDuel.ChangePosition(c, e, tp, REASON_COST, pos2)
        else
            RushDuel.ChangePosition(c, e, tp, REASON_COST)
        end
        return true
    end
end
```
