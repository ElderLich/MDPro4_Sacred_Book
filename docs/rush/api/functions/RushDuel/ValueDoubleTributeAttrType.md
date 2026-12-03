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

## Used By

[Explore 2 Rush card scripts referencing `RushDuel.ValueDoubleTributeAttrType`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.ValueDoubleTributeAttrType).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Light Effigy | `120252014` | [Rush/Scripts/c120252014.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120252014.lua) | 1 |
| Dark Effigy | `120253032` | [Rush/Scripts/c120253032.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120253032.lua) | 1 |

## Script Examples

### Light Effigy (`120252014`)

Source: [Rush/Scripts/c120252014.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120252014.lua)

```lua
end
--Double Tribute
cm.trival=RD.ValueDoubleTributeAttrType(ATTRIBUTE_LIGHT,TYPE_NORMAL,true)
```

### Dark Effigy (`120253032`)

Source: [Rush/Scripts/c120253032.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120253032.lua)

```lua
end
--Double Tribute
cm.trival=RD.ValueDoubleTributeAttrType(ATTRIBUTE_DARK,TYPE_NORMAL,true)
```
