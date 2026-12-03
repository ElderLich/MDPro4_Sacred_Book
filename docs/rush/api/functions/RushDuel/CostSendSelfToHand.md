# RushDuel.CostSendSelfToHand

Alias: `RD.CostSendSelfToHand`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendSelfToHand()
```

## Description

Returns a cost callback that checks whether the handler can return to the hand as a cost, then sends it and any Maximum components with REASON_COST.

### Upstream source comment

```text
代价: 让自己场上表侧表示的这张卡返回手卡
```


## Source

[`Rush/Utilities/RDCost.lua:505`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L505)

```lua
function RushDuel.CostSendSelfToHand()
    return function(e, tp, eg, ep, ev, re, r, rp, chk)
        if chk == 0 then
            return e:GetHandler():IsAbleToHandAsCost()
        end
        Duel.SendtoHand(RushDuel.ToMaximunGroup(e:GetHandler()), nil, REASON_COST)
        return true
    end
end
```

## Used By

[Explore 1 Rush card script referencing `RushDuel.CostSendSelfToHand`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.CostSendSelfToHand).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Star Replacer | `120244022` | [Rush/Scripts/c120244022.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120244022.lua) | 1 |

## Script Examples

### Star Replacer (`120244022`)

Source: [Rush/Scripts/c120244022.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120244022.lua)

```lua
	return Duel.GetFieldGroupCount(tp,LOCATION_MZONE,0)<=1
end
cm.cost=RD.CostSendSelfToHand()
function cm.target(e,tp,eg,ep,ev,re,r,rp,chk)
	if chk==0 then return Duel.GetMZoneCount(tp)>0
```
