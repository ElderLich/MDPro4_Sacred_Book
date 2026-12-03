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

## Used By

[Explore 2 Rush card scripts referencing `RushDuel.CostSendDeckTopAnyToGrave`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.CostSendDeckTopAnyToGrave).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Card Trooper | `120109044` | [Rush/Scripts/c120109044.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120109044.lua) | 1 |
| Vi-FRND | `120246059` | [Rush/Scripts/c120246059.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120246059.lua) | 1 |

## Script Examples

### Card Trooper (`120109044`)

Source: [Rush/Scripts/c120109044.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120109044.lua)

```lua
	return Duel.GetFieldGroupCount(tp,LOCATION_DECK,0)>9
end
cm.cost=RD.CostSendDeckTopAnyToGrave(aux.Stringid(m,1),1,3,Group.GetCount)
function cm.operation(e,tp,eg,ep,ev,re,r,rp)
	local c=e:GetHandler()
```

### Vi-FRND (`120246059`)

Source: [Rush/Scripts/c120246059.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120246059.lua)

```lua
	return c:IsCode(list[1],list[2],list[3],list[4],list[5])
end
cm.cost=RD.CostSendDeckTopAnyToGrave(aux.Stringid(m,1),1,5)
function cm.operation(e,tp,eg,ep,ev,re,r,rp)
	local c=e:GetHandler()
```
