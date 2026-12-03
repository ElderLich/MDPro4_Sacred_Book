# RushDuel.IsPreviousLevel

Alias: `RD.IsPreviousLevel`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsPreviousLevel(card, level)
```

## Description

Checks the previous on-field Level for exact equality. Read it when the effect cares about the monster as it existed on the field.

### Upstream source comment

```text
条件: 位置变化前的等级
```


## Source

[`Rush/Utilities/RDCondition.lua:214`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L214)

```lua
function RushDuel.IsPreviousLevel(card, level)
    return card:GetPreviousLevelOnField() == level
end
```
