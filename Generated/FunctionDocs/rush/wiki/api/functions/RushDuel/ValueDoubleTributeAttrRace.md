# RushDuel.ValueDoubleTributeAttrRace

Alias: `RD.ValueDoubleTributeAttrRace`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.ValueDoubleTributeAttrRace(attribute, race, ignore)
```

## Description

Builds a double-Tribute value callback that checks the summon candidate's Attribute and race. Both supplied criteria must match, and nil leaves a criterion unrestricted.

### Upstream source comment

```text
效果值: 双重解放 属性/种族
```


## Source

[`Rush/Utilities/RDValue.lua:65`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDValue.lua#L65)

```lua
function RushDuel.ValueDoubleTributeAttrRace(attribute, race, ignore)
    return RushDuel.ValueDoubleTributeMix(ignore, nil, attribute, nil, nil, race, nil, nil)
end
```
