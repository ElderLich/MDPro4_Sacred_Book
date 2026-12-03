# RushDuel.FlatTable

Alias: `RD.FlatTable`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.FlatTable(...)
```

## Description

Returns one array containing the supplied arguments and all leaves of their nested sequence tables, preserving their order.

### Upstream source comment

```text
抹平表
```


## Source

[`Rush/Utilities/RDBase.lua:313`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDBase.lua#L313)

```lua
function RushDuel.FlatTable(...)
    local result = {}
    for _, item in ipairs({...}) do
        if type(item) == "table" then
            local datas = RushDuel.FlatTable(table.unpack(item))
            for _, data in ipairs(datas) do
                table.insert(result, data)
            end
        else
            table.insert(result, item)
        end
    end
    return result
end
```

## Used By

The Rush card-script index contains no direct reference to `RushDuel.FlatTable`.
