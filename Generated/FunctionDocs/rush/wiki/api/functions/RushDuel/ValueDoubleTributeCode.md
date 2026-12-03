# RushDuel.ValueDoubleTributeCode

Alias: `RD.ValueDoubleTributeCode`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.ValueDoubleTributeCode(code, ignore)
```

## Description

Builds a double-Tribute value callback for a monster with the specified passcode. The optional ignore flag allows an existing grant to be skipped when testing a later grant for duplication.

### Upstream source comment

```text
效果值: 双重解放 卡名
```


## Source

[`Rush/Utilities/RDValue.lua:61`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDValue.lua#L61)

```lua
function RushDuel.ValueDoubleTributeCode(code, ignore)
    return RushDuel.ValueDoubleTributeMix(ignore, code, nil, nil, nil, nil, nil, nil)
end
```
