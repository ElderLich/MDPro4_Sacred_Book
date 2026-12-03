# RushDuel.CanSelect

Alias: `RD.CanSelect`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CanSelect(any desc, any hint, any player, any group, any check, any min, any max, ... any) -> Group|nil
```

## Description

Asks the player whether to select. Declining returns nil; canceling the card selection returns to the yes/no prompt. A completed selection returns its Group.

## Returns

- `Group|nil`: Selected Group, or nil when the player declines.

## Source

[`Rush/Utilities/RDFunction.lua:45`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFunction.lua#L45)

```lua
function RushDuel.CanSelect(desc, hint, player, group, check, min, max, ...)
    ::cancel::
    if Duel.SelectYesNo(player, desc) then
        local sg = RushDuel.Select(hint, player, group, check, true, min, max, ...)
        if sg == nil then
            goto cancel
        else
            return sg
        end
    else
        return nil
    end
end
```
