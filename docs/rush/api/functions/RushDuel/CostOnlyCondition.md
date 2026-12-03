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

## Used By

[Explore 2 Rush card scripts referencing `RushDuel.CostOnlyCondition`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.CostOnlyCondition).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Mad Rare Rappid | `120310013` | [Rush/Scripts/c120310013.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120310013.lua) | 1 |
| Ace Sword Slash | `120294052` | [Rush/Scripts/c120294052.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120294052.lua) | 1 |

## Script Examples

### Mad Rare Rappid (`120310013`)

Source: [Rush/Scripts/c120310013.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120310013.lua)

```lua
end
cm.cost1=RD.CostSendHandToGrave(Card.IsAbleToGraveAsCost,1,1)
cm.cost2=RD.CostOnlyCondition(cm.condition)
cm.cost=RD.CostChoose(aux.Stringid(m,1),cm.cost1,aux.Stringid(m,2),cm.cost2)
function cm.target(e,tp,eg,ep,ev,re,r,rp,chk)
```

### Ace Sword Slash (`120294052`)

Source: [Rush/Scripts/c120294052.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120294052.lua)

```lua
end
cm.cost1=RD.CostSendHandToGrave(Card.IsAbleToGraveAsCost,2,2)
cm.cost2=RD.CostOnlyCondition(cm.condition)
cm.cost=RD.CostChoose(aux.Stringid(m,0),cm.cost1,aux.Stringid(m,1),cm.cost2)
function cm.target(e,tp,eg,ep,ev,re,r,rp,chk)
```
