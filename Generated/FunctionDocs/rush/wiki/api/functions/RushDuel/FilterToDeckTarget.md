# RushDuel.FilterToDeckTarget

Alias: `RD.FilterToDeckTarget`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.FilterToDeckTarget(card, effect, player, reason, hints)
```

## Description

Checks Rush protection against returning a card to the Deck and records a blocking protection's handler in hints. Returns true if the move passes, including when the incoming effect ignores immunity.

### Upstream source comment

```text
过滤可以加入卡组的卡
```


## Source

[`Rush/Utilities/RDAction.lua:354`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L354)

::: details Read the full Lua implementation

```lua
function RushDuel.FilterToDeckTarget(card, effect, player, reason, hints)
    if effect:IsHasProperty(EFFECT_FLAG_IGNORE_IMMUNE) then
        return true
    end
    local effects = {card:IsHasEffect(EFFECT_CANNOT_TO_DECK_EFFECT)}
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
