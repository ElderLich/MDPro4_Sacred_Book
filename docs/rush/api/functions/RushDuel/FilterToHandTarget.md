# RushDuel.FilterToHandTarget

Alias: `RD.FilterToHandTarget`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.FilterToHandTarget(card, effect, player, reason, hints)
```

## Description

Checks Rush protection against returning a card to hand and adds a blocking protection's handler to hints. Returns true if the move passes, including when the incoming effect ignores immunity.

### Upstream source comment

```text
过滤可以加入手卡的卡
```


## Source

[`Rush/Utilities/RDAction.lua:255`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L255)

::: details Read the full Lua implementation

```lua
function RushDuel.FilterToHandTarget(card, effect, player, reason, hints)
    if effect:IsHasProperty(EFFECT_FLAG_IGNORE_IMMUNE) then
        return true
    end
    local effects = {card:IsHasEffect(EFFECT_CANNOT_TO_HAND_EFFECT)}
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

:::

## Used By

The Rush library uses this helper inside [`RushDuel.SendToHandAndExists`](/rush/api/functions/RushDuel/SendToHandAndExists).

```lua
local group = RushDuel.ToGroup(target):Filter(RushDuel.FilterToHandTarget, nil, effect, player, reason, hints)
```

[Read the call in RDAction.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L279)
