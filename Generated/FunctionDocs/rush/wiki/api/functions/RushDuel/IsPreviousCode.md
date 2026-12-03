# RushDuel.IsPreviousCode

Alias: `RD.IsPreviousCode`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsPreviousCode(card, code)
```

## Description

Compares the first value returned by GetPreviousCodeOnField() with code. Use for an exact passcode check against the card's saved on-field state.

### Upstream source comment

```text
条件: 位置变化前的类型
```


## Source

[`Rush/Utilities/RDCondition.lua:198`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L198)

```lua
function RushDuel.IsPreviousCode(card, code)
    return card:GetPreviousCodeOnField() == code
end
```
