# RushDuel.IsSameCode

Alias: `RD.IsSameCode`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsSameCode(card1, card2)
```

## Description

Returns whether card1 matches the current card code of card2, including name changes.

### Upstream source comment

```text
条件: 是否为同名卡
```


## Source

[`Rush/Utilities/RDLegend.lua:36`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDLegend.lua#L36)

```lua
function RushDuel.IsSameCode(card1, card2)
    return card1:IsCode(card2:GetCode())
end
```
