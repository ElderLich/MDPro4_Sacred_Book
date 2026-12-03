# RushDuel.IsPreviousLevelBelow

Alias: `RD.IsPreviousLevelBelow`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsPreviousLevelBelow(card, level)
```

## Description

Requires a positive previous on-field Level no greater than level. The lower bound excludes a previous Level of zero.

### Upstream source comment

```text
条件: 位置变化前的等级小于
```


## Source

[`Rush/Utilities/RDCondition.lua:222`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L222)

```lua
function RushDuel.IsPreviousLevelBelow(card, level)
    return card:GetPreviousLevelOnField() > 0 and card:GetPreviousLevelOnField() <= level
end
```
