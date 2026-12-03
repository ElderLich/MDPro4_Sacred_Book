# RushDuel.InitLegend

Alias: `RD.InitLegend`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.InitLegend()
```

## Description

Compatibility entry point with an empty body in this snapshot. Calling it does not mark any cards as Legend.

### Upstream source comment

```text
初始化传说卡
```


## Source

[`Rush/Utilities/RDLegend.lua:11`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDLegend.lua#L11)

```lua
function RushDuel.InitLegend()
    -- local g = Duel.GetMatchingGroup(RushDuel.IsLegendCard, 0, 0xff, 0xff, nil, true)
    -- g:ForEach(RushDuel.InitLegendCard)
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.Init`](/rush/api/functions/RushDuel/Init).

```lua
RushDuel.InitLegend()
```

[Read the call in RDRule.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDRule.lua#L17)
