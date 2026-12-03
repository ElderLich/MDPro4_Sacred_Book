# RushDuel.FilterChangePositionTarget

Alias: `RD.FilterChangePositionTarget`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.FilterChangePositionTarget(card, effect, player, reason, hints)
```

## Description

Checks Rush position-change protection. If a protection has value 1 or its callback accepts the incoming effect, reason and player, adds its handler to hints and returns false. Otherwise returns true.

### Upstream source comment

```text
过滤可以改变表示形式的卡
```


## Source

[`Rush/Utilities/RDAction.lua:221`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L221)

```lua
function RushDuel.FilterChangePositionTarget(card, effect, player, reason, hints)
    local effects = {card:IsHasEffect(EFFECT_CANNOT_CHANGE_POSITION_EFFECT)}
    for i, e in ipairs(effects) do
        local value = e:GetValue()
        if value == 1 then
            hints:AddCard(e:GetHandler())
            return false
        elseif type(value) == "function" and value(e, effect, reason, player) then
            hints:AddCard(e:GetHandler())
            return false
        end
    end
    return true
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.ChangePosition`](/rush/api/functions/RushDuel/ChangePosition).

```lua
local group = RushDuel.ToGroup(target):Filter(RushDuel.FilterChangePositionTarget, nil, effect, player, reason, hints)
```

[Read the call in RDAction.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L238)
