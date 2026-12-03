# RushDuel.RevealDeckTopAndSelect

Alias: `RD.RevealDeckTopAndSelect`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.RevealDeckTopAndSelect(player, count, hint, filter, min, max, ...)
```

## Description

Reveals count cards and returns the selected matching cards and the rest of the revealed cards as two Groups. Too few matches yields an empty selection. With min zero, selecting nothing can yield no return values.

### Upstream source comment

```text
操作: 翻开卡组并选择卡
```


## Source

[`Rush/Utilities/RDAction.lua:427`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L427)

```lua
function RushDuel.RevealDeckTopAndSelect(player, count, hint, filter, min, max, ...)
    Duel.ConfirmDecktop(player, count)
    local g = Duel.GetDecktopGroup(player, count)
    local mg = g:Filter(filter, nil, ...)
    if #mg >= min then
        local sg = RushDuel.Select(hint, player, mg, nil, false, min, max)
        if sg and #sg > 0 then
            g:Sub(sg)
            return sg, g
        end
    else
        return Group.CreateGroup(), g
    end
end
```
