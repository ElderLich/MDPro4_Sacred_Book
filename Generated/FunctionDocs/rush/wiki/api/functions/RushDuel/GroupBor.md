# RushDuel.GroupBor

Alias: `RD.GroupBor`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.GroupBor(g, func, ...)
```

## Description

Returns the bitwise OR of func(card, ...) for every card in g, starting at zero. Use it to combine property masks across a Group.

### Upstream source comment

```text
对卡片组里的全部卡片作位或运算
```


## Source

[`Rush/Utilities/RDFunction.lua:79`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFunction.lua#L79)

```lua
function RushDuel.GroupBor(g, func, ...)
    local result = 0
    local args = {...}
    g:ForEach(function(tc)
        result = result | func(tc, table.unpack(args))
    end)
    return result
end
```
