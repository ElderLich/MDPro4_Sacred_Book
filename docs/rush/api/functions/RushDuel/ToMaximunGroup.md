# RushDuel.ToMaximunGroup

Alias: `RD.ToMaximunGroup`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.ToMaximunGroup(Group|Card|Effect target) -> Group
```

## Description

Converts the input to a Group and includes overlay components of cards satisfying RD.IsMaximumMode. The upstream name is spelled ToMaximunGroup; preserve that spelling.

## Parameters

- `target` `Group|Card|Effect` — Object to convert and expand.

## Returns

- `Group`: Group including Maximum components.

## Source

[`Rush/Utilities/RDFunction.lua:112`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFunction.lua#L112)

```lua
function RushDuel.ToMaximunGroup(target)
    local g = RushDuel.ToGroup(target)
    local overlay = Group.CreateGroup()
    g:ForEach(function(tc)
        if RushDuel.IsMaximumMode(tc) then
            overlay:Merge(tc:GetOverlayGroup())
        end
    end)
    g:Merge(overlay)
    return g
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.SendToDeckSort`](/rush/api/functions/RushDuel/SendToDeckSort).

```lua
local g = RushDuel.ToMaximunGroup(target)
```

[Read the call in RDFunction.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFunction.lua#L164)

Also used by [`RushDuel.CostSendSelfToGrave`](/rush/api/functions/RushDuel/CostSendSelfToGrave), [`RushDuel.CostSendSelfToExtra`](/rush/api/functions/RushDuel/CostSendSelfToExtra), [`RushDuel.CostSendSelfToHand`](/rush/api/functions/RushDuel/CostSendSelfToHand), [`RushDuel.SendToHandAndExists`](/rush/api/functions/RushDuel/SendToHandAndExists), [`RushDuel.SendToGraveAndExists`](/rush/api/functions/RushDuel/SendToGraveAndExists), [`RushDuel.SendToDeckAndExists`](/rush/api/functions/RushDuel/SendToDeckAndExists), [`RushDuel.SendToDeckTop`](/rush/api/functions/RushDuel/SendToDeckTop), [`RushDuel.SendToDeckBottom`](/rush/api/functions/RushDuel/SendToDeckBottom).
