# RushDuel.IsPreviousLevelAbove

Alias: `RD.IsPreviousLevelAbove`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsPreviousLevelAbove(card, level)
```

## Description

Checks whether the previous on-field Level is greater than or equal to level.

### Upstream source comment

```text
条件: 位置变化前的等级大于
```


## Source

[`Rush/Utilities/RDCondition.lua:218`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L218)

```lua
function RushDuel.IsPreviousLevelAbove(card, level)
    return card:GetPreviousLevelOnField() >= level
end
```
