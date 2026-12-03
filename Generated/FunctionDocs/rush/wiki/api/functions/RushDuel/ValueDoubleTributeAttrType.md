# RushDuel.ValueDoubleTributeAttrType

Alias: `RD.ValueDoubleTributeAttrType`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.ValueDoubleTributeAttrType(attribute, type, ignore)
```

## Description

Builds a double-Tribute value callback that requires the specified Attribute and card type on the summon candidate. Pass nil for either unrestricted criterion.

### Upstream source comment

```text
效果值: 双重解放 属性/类型
```


## Source

[`Rush/Utilities/RDValue.lua:69`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDValue.lua#L69)

```lua
function RushDuel.ValueDoubleTributeAttrType(attribute, type, ignore)
    return RushDuel.ValueDoubleTributeMix(ignore, nil, attribute, type, nil, nil, nil, nil)
end
```
