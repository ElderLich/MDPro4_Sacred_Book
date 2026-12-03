# RushDuel.AdvanceMaterialCheckValue

Alias: `RD.AdvanceMaterialCheckValue`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AdvanceMaterialCheckValue(getter)
```

## Description

Builds the material callback that weights getter(card, numberOfCards, requiredTributes) by each card's Tribute contribution. Writes two totals on the linked effect when either of two cards could count double, or repeats the same total when the contribution is determined.


## Source

[`Rush/Utilities/RDSummon.lua:256`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L256)

::: details Read the full Lua implementation

```lua
function RushDuel.AdvanceMaterialCheckValue(getter)
    return function(e, c)
        local g = c:GetMaterial()
        local mat = RushDuel.GetTributeCount(c)
        local count = #g
        local value1, value2 = 0, 0
        if count == 1 then
            value1 = getter(g:GetFirst(), count, mat) * mat
            value2 = value1
        elseif count == 2 then
            local tc1, tc2 = g:GetFirst(), g:GetNext()
            if mat == 2 then
                value1 = getter(tc1, count, mat) + getter(tc2, count, mat)
                value2 = value1
            elseif mat == 3 then
                local ng, dg = RushDuel.SplitTribute(c)
                if #dg == 1 then
                    value1 = getter(ng:GetFirst(), count, mat) + getter(dg:GetFirst(), count, mat) * 2
                    value2 = value1
                else
                    value1 = getter(tc1, count, mat) * 2 + getter(tc2, count, mat)
                    value2 = getter(tc1, count, mat) + getter(tc2, count, mat) * 2
                end
            end
        elseif count == 3 then
            value1 = g:GetSum(getter, count, mat)
            value2 = value1
        end
        e:GetLabelObject():SetLabel(value1, value2)
    end
end
```

:::

## Used By

The Rush library uses this helper inside [`RushDuel.AdvanceMaterialCheck`](/rush/api/functions/RushDuel/AdvanceMaterialCheck).

```lua
e:SetValue(RushDuel.AdvanceMaterialCheckValue(getter))
```

[Read the call in RDSummon.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L252)
