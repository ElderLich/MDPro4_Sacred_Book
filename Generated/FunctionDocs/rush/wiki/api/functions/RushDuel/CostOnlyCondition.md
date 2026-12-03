# RushDuel.CostOnlyCondition

Alias: `RD.CostOnlyCondition`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostOnlyCondition(condition)
```

## Description

Returns a cost callback that forwards the full cost arguments, including chk, to condition and returns its result. All payment or side effects come from that supplied function.

### Upstream source comment

```text
代价: 只有条件
```


## Source

[`Rush/Utilities/RDCost.lua:140`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L140)

```lua
function RushDuel.CostOnlyCondition(condition)
    return function(e, tp, eg, ep, ev, re, r, rp, chk)
        return condition(e, tp, eg, ep, ev, re, r, rp, chk)
    end
end
```
