# RushDuel.ValueDoubleTributeLvAttrRace

Alias: `RD.ValueDoubleTributeLvAttrRace`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.ValueDoubleTributeLvAttrRace(level, attribute, race, ignore)
```

## Description

Builds a double-Tribute value callback that checks exact Level, Attribute and race on the monster to be Summoned. Double Twin Dragon passes (7, nil, RACE_DRAGON), so any Attribute qualifies for a Level 7 Dragon.

### Upstream source comment

```text
效果值: 双重解放 等级/属性/种族
```


## Source

[`Rush/Utilities/RDValue.lua:73`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDValue.lua#L73)

```lua
function RushDuel.ValueDoubleTributeLvAttrRace(level, attribute, race, ignore)
    return RushDuel.ValueDoubleTributeMix(ignore, nil, attribute, nil, level, race, nil, nil)
end
```
