# RushDuel.IsSameOriginalCode

Alias: `RD.IsSameOriginalCode`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsSameOriginalCode(card1, card2)
```

## Description

Returns whether the two cards share an original rule code, using the codes recognized by the original-name rules.

### Upstream source comment

```text
条件: 是否为原本卡名相同的卡
```


## Source

[`Rush/Utilities/RDLegend.lua:41`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDLegend.lua#L41)

```lua
function RushDuel.IsSameOriginalCode(card1, card2)
    return card1:IsOriginalCodeRule(card2:GetOriginalCodeRule())
end
```
