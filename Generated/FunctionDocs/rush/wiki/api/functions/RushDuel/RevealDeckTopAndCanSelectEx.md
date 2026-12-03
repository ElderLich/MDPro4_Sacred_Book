# RushDuel.RevealDeckTopAndCanSelectEx

Alias: `RD.RevealDeckTopAndCanSelectEx`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.RevealDeckTopAndCanSelectEx(player, count, exg, desc, hint, filter, min, max, ...)
```

## Description

Reveals the top cards, filters them, then adds exg to the choices without filtering it. Returns the selected cards and the unselected revealed cards. The second Group only contains Deck cards from the reveal.

### Upstream source comment

```text
操作: 翻开卡组并可以选择卡(包含额外的卡片组)
```


## Source

[`Rush/Utilities/RDAction.lua:470`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L470)

```lua
function RushDuel.RevealDeckTopAndCanSelectEx(player, count, exg, desc, hint, filter, min, max, ...)
    Duel.ConfirmDecktop(player, count)
    local g = Duel.GetDecktopGroup(player, count)
    local mg = g:Filter(filter, nil, ...)
    mg:Merge(exg)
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
