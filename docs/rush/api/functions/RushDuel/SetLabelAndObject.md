# RushDuel.SetLabelAndObject

Alias: `RD.SetLabelAndObject`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SetLabelAndObject(effect, target, set_label, set_object)
```

## Description

Calls set_label and set_object on target when supplied and writes their results into effect's label and label object respectively. Skips the update when either effect or target is absent.

### Upstream source comment

```text
为效果设置标签
```


## Source

[`Rush/Utilities/RDFunction.lua:5`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFunction.lua#L5)

```lua
function RushDuel.SetLabelAndObject(effect, target, set_label, set_object)
    if effect ~= nil and target ~= nil then
        if set_label ~= nil then
            effect:SetLabel(set_label(target))
        end
        if set_object ~= nil then
            effect:SetLabelObject(set_object(target))
        end
    end
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.CostShowHand`](/rush/api/functions/RushDuel/CostShowHand).

```lua
RushDuel.SetLabelAndObject(e, g, set_label, set_object)
```

[Read the call in RDCost.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L209)

Also used by [`RushDuel.CostShowGroupHand`](/rush/api/functions/RushDuel/CostShowGroupHand), [`RushDuel.CostShowExtra`](/rush/api/functions/RushDuel/CostShowExtra), [`RushDuel.CostShowGroupExtra`](/rush/api/functions/RushDuel/CostShowGroupExtra), [`RushDuel.CostSendDeckTopToGrave`](/rush/api/functions/RushDuel/CostSendDeckTopToGrave), [`RushDuel.CostSendDeckTopAnyToGrave`](/rush/api/functions/RushDuel/CostSendDeckTopAnyToGrave), [`RushDuel.CostSendDeckBottomToGrave`](/rush/api/functions/RushDuel/CostSendDeckBottomToGrave).
