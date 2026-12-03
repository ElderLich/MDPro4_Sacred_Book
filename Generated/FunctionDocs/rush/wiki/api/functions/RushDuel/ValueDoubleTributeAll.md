# RushDuel.ValueDoubleTributeAll

Alias: `RD.ValueDoubleTributeAll`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.ValueDoubleTributeAll(ignore)
```

## Description

Builds an unconditional double-Tribute value callback. When a grant checker calls it with nil for the effect, it returns ignore and the value 1 to indicate unrestricted coverage.

### Upstream source comment

```text
效果值: 双重解放 全范围
```


## Source

[`Rush/Utilities/RDValue.lua:52`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDValue.lua#L52)

```lua
function RushDuel.ValueDoubleTributeAll(ignore)
    return function(e, c)
        if e == nil then
            return ignore, 1
        end
        return true
    end
end
```
