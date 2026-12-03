# RushDuel.SendDeckTopToGraveAndCanSelect

Alias: `RD.SendDeckTopToGraveAndCanSelect`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SendDeckTopToGraveAndCanSelect(player, count, desc, hint, filter, min, max, ...)
```

## Description

Sends the top cards first, then offers a choice among matching operated cards. Returns the selection and the remaining operated cards. Declining leaves the first Group empty.

### Upstream source comment

```text
操作: 从卡组上面把卡送去墓地, 并可以选择被送去墓地的卡片
```


## Source

[`Rush/Utilities/RDAction.lua:501`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L501)

```lua
function RushDuel.SendDeckTopToGraveAndCanSelect(player, count, desc, hint, filter, min, max, ...)
    if Duel.DiscardDeck(player, count, REASON_EFFECT) ~= 0 then
        local g = Duel.GetOperatedGroup()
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
    return Group.CreateGroup(), Group.CreateGroup()
end
```
