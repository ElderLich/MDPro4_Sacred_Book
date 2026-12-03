# RushDuel.IsPreviousType

Alias: `RD.IsPreviousType`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsPreviousType(card, type)
```

## Description

Returns true if the previous on-field type and the supplied type mask share any bit. A combined mask accepts any matching type.

### Upstream source comment

```text
条件: 位置变化前的类型
```


## Source

[`Rush/Utilities/RDCondition.lua:202`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L202)

```lua
function RushDuel.IsPreviousType(card, type)
    return (card:GetPreviousTypeOnField() & type) ~= 0
end
```
