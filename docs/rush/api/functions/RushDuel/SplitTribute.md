# RushDuel.SplitTribute

Alias: `RD.SplitTribute`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SplitTribute(card, group)
```

## Description

Returns two Groups from group or the summoned card's materials. The first contains ordinary Tributes and the second contains cards eligible to count as double Tributes for this monster.

### Upstream source comment

```text
分割上级召唤的解放怪兽
```


## Source

[`Rush/Utilities/RDSummon.lua:233`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L233)

```lua
function RushDuel.SplitTribute(card, group)
    local g = group or card:GetMaterial()
    local normal, double = Group.CreateGroup(), Group.CreateGroup()
    g:ForEach(function(tc)
        if RushDuel.IsCanDoubleTribute(tc, card) then
            double:AddCard(tc)
        else
            normal:AddCard(tc)
        end
    end)
    return normal, double
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.AdvanceMaterialCheckValue`](/rush/api/functions/RushDuel/AdvanceMaterialCheckValue).

```lua
local ng, dg = RushDuel.SplitTribute(c)
```

[Read the call in RDSummon.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L271)
