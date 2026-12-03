# RushDuel.CostSendDeckTopAnyToGrave

Alias: `RD.CostSendDeckTopAnyToGrave`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendDeckTopAnyToGrave(desc, min, max, set_label, set_object)
```

## Description

Builds a cost that checks the minimum permitted Deck send, then lists the payable counts between min and max. The player announces one, sends that many top cards with REASON_COST and can store the operated Group through label callbacks.

### Upstream source comment

```text
代价: 从卡组上面把任意数量的卡送去墓地
```


## Source

[`Rush/Utilities/RDCost.lua:253`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L253)

::: details Read the full Lua implementation

```lua
function RushDuel.CostSendDeckTopAnyToGrave(desc, min, max, set_label, set_object)
    return function(e, tp, eg, ep, ev, re, r, rp, chk)
        if chk == 0 then
            return Duel.IsPlayerCanDiscardDeckAsCost(tp, min)
        end
        local ops = {}
        for i = min, max do
            if Duel.IsPlayerCanDiscardDeckAsCost(tp, i) then
                table.insert(ops, i)
            end
        end
        Duel.Hint(HINT_SELECTMSG, tp, desc)
        local count = Duel.AnnounceNumber(tp, table.unpack(ops))
        if Duel.DiscardDeck(tp, count, REASON_COST) ~= 0 and (set_label ~= nil or set_object ~= nil) then
            local og = Duel.GetOperatedGroup()
            RushDuel.SetLabelAndObject(e, og, set_label, set_object)
        end
        return true
    end
end
```

:::
