# RushDuel.RevealDeckTopAndCanSelectGroup

Alias: `RD.RevealDeckTopAndCanSelectGroup`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.RevealDeckTopAndCanSelectGroup(player, count, desc, hint, filter, check, min, max, ...)
```

## Description

Reveals the top cards and offers a subgroup choice that must satisfy check as well as the size limits. Returns the selected Group and the remaining revealed cards, including all revealed cards when declined.

### Upstream source comment

```text
操作: 翻开卡组并可以选择卡 (子卡片组)
```


## Source

[`Rush/Utilities/RDAction.lua:456`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L456)

```lua
function RushDuel.RevealDeckTopAndCanSelectGroup(player, count, desc, hint, filter, check, min, max, ...)
    Duel.ConfirmDecktop(player, count)
    local g = Duel.GetDecktopGroup(player, count)
    local mg = g:Filter(filter, nil, ...)
    if mg:CheckSubGroup(check, min, max, ...) then
        local sg = RushDuel.CanSelect(desc, hint, player, mg, check, min, max, ...)
        if sg and #sg > 0 then
            g:Sub(sg)
            return sg, g
        end
    end
    return Group.CreateGroup(), g
end
```
