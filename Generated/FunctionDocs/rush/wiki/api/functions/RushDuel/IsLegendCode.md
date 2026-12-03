# RushDuel.IsLegendCode

Alias: `RD.IsLegendCode`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsLegendCode(card, ...)
```

## Description

Returns whether card currently has any supplied card code. Call IsLegendCard separately when the effect also requires Legend status.

### Upstream source comment

```text
条件: 是否为传说卡的卡名
```


## Source

[`Rush/Utilities/RDLegend.lua:31`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDLegend.lua#L31)

```lua
function RushDuel.IsLegendCode(card, ...)
    return card:IsCode(table.unpack({...}))
end
```
