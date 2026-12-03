# RushDuel.FlatCheck

Alias: `RD.FlatCheck`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.FlatCheck(check, ...)
```

## Description

Recursively visits the supplied arguments and nested sequence tables and returns true as soon as check accepts a leaf. Returns false if none qualifies.

### Upstream source comment

```text
递归检查表
```


## Source

[`Rush/Utilities/RDBase.lua:328`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDBase.lua#L328)

::: details Read the full Lua implementation

```lua
function RushDuel.FlatCheck(check, ...)
    for _, item in ipairs({...}) do
        if type(item) == "table" then
            if RushDuel.FlatCheck(check, table.unpack(item)) then
                return true
            end
        elseif check(item) then
            return true
        end
    end
    return false
end

-- 重载 ForEach
if not Group.ForEach then
    Group.ForEach = function(g, func, ...)
        local tc = g:GetFirst()
        while tc do
            func(tc, ...)
            tc = g:GetNext()
        end
    end
end
```

:::

## Used By

The Rush card-script index contains no direct reference to `RushDuel.FlatCheck`.
