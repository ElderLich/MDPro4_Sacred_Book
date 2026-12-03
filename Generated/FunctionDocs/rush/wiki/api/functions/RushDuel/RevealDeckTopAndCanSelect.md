# RushDuel.RevealDeckTopAndCanSelect

Alias: `RD.RevealDeckTopAndCanSelect`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.RevealDeckTopAndCanSelect(player, count, desc, hint, filter, min, max, ...)
```

## Description

Reveals count cards, then offers the choice to select matching cards. Returns the selected Group and the unselected revealed cards. Declining leaves the whole revealed Group in the second result.

### Upstream source comment

```text
操作: 翻开卡组并可以选择卡
```


## Source

[`Rush/Utilities/RDAction.lua:442`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L442)

```lua
function RushDuel.RevealDeckTopAndCanSelect(player, count, desc, hint, filter, min, max, ...)
    Duel.ConfirmDecktop(player, count)
    local g = Duel.GetDecktopGroup(player, count)
    local mg = g:Filter(filter, nil, ...)
    if #mg >= min then
        local sg = RushDuel.CanSelect(desc, hint, player, mg, nil, min, max)
        if sg and #sg > 0 then
            g:Sub(sg)
            return sg, g
        end
    end
    return Group.CreateGroup(), g
end
```
