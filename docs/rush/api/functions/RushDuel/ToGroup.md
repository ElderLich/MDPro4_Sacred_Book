# RushDuel.ToGroup

Alias: `RD.ToGroup`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.ToGroup(Group|Card|Effect target) -> Group
```

## Description

Creates a new Group from a Group, Card or Effect (using the Effect handler). Unsupported input produces an empty Group.

## Parameters

- `target` `Group|Card|Effect` — Object to convert.

## Returns

- `Group`: New Group containing the supplied cards or handler.

## Source

[`Rush/Utilities/RDFunction.lua:98`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFunction.lua#L98)

```lua
function RushDuel.ToGroup(target)
    local type = Auxiliary.GetValueType(target)
    local g = Group.CreateGroup()
    if type == "Group" then
        g:Merge(target)
    elseif type == "Card" then
        g:AddCard(target)
    elseif type == "Effect" then
        g:AddCard(target:GetHandler())
    end
    return g
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.ToMaximunGroup`](/rush/api/functions/RushDuel/ToMaximunGroup).

```lua
local g = RushDuel.ToGroup(target)
```

[Read the call in RDFunction.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFunction.lua#L113)

Also used by [`RushDuel.ChangePosition`](/rush/api/functions/RushDuel/ChangePosition), [`RushDuel.SendToHandAndExists`](/rush/api/functions/RushDuel/SendToHandAndExists), [`RushDuel.SendToDeckAndExists`](/rush/api/functions/RushDuel/SendToDeckAndExists), [`RushDuel.SendToDeckTop`](/rush/api/functions/RushDuel/SendToDeckTop), [`RushDuel.SendToDeckBottom`](/rush/api/functions/RushDuel/SendToDeckBottom), [`RushDuel.CanRitualSummonWithMaterial`](/rush/api/functions/RushDuel/CanRitualSummonWithMaterial).
