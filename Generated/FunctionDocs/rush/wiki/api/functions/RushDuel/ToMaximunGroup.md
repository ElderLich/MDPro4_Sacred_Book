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
