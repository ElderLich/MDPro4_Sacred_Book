# RushDuel.CostSendDeckBottomToGrave

Alias: `RD.CostSendDeckBottomToGrave`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendDeckBottomToGrave(count, set_label, set_object)
```

## Description

Builds a cost that checks eligibility with Duel.IsPlayerCanDiscardDeckAsCost, retrieves the specified number of bottom cards, disables the shuffle check and sends them to the GY. Successful movement can populate the effect's label or label object.

### Upstream source comment

```text
代价: 从卡组下面把卡送去墓地
```


## Source

[`Rush/Utilities/RDCost.lua:274`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L274)

```lua
function RushDuel.CostSendDeckBottomToGrave(count, set_label, set_object)
    return function(e, tp, eg, ep, ev, re, r, rp, chk)
        if chk == 0 then
            return Duel.IsPlayerCanDiscardDeckAsCost(tp, count)
        end
        local dg = RushDuel.GetDeckBottomGroup(tp, count)
        Duel.DisableShuffleCheck()
        if Duel.SendtoGrave(dg, REASON_COST) ~= 0 and (set_label ~= nil or set_object ~= nil) then
            local og = Duel.GetOperatedGroup()
            RushDuel.SetLabelAndObject(e, og, set_label, set_object)
        end
        return true
    end
end
```
