# RushDuel.SendOpponentHandToGrave

Alias: `RD.SendOpponentHandToGrave`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SendOpponentHandToGrave(tp, hint, min, max)
```

## Description

Lets tp choose a legal quantity, then sends that many randomly selected cards from the opponent's hand to the GY by effect. Returns the moved count or zero when the minimum cannot be met.

### Upstream source comment

```text
操作: 随机选对方的手卡送去墓地
```


## Source

[`Rush/Utilities/RDAction.lua:317`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L317)

::: details Read the full Lua implementation

```lua
function RushDuel.SendOpponentHandToGrave(tp, hint, min, max)
    local g = Duel.GetFieldGroup(tp, 0, LOCATION_HAND)
    local ct = #g
    if ct < min then
        return 0
    end
    local ops = {}
    for i = min, math.min(max, ct) do
        table.insert(ops, i)
    end
    local ac = 0
    if #ops == 1 then
        ac = table.remove(ops)
    elseif #ops > 1 then
        Duel.Hint(HINT_SELECTMSG, tp, HINTMSG_OPERATE_COUNT)
        ac = Duel.AnnounceNumber(tp, table.unpack(ops))
    end
    if ac > 0 then
        local sg = g:RandomSelect(tp, ac)
        return Duel.SendtoGrave(sg, REASON_EFFECT)
    end
    return 0
end
```

:::
