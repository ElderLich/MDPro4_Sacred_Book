# RushDuel.IsPreviousAttribute

Alias: `RD.IsPreviousAttribute`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsPreviousAttribute(card, attr)
```

## Description

Returns true if the card's previous on-field Attribute shares any bit with attr. Supply a combined Attribute mask to accept alternatives.

### Upstream source comment

```text
条件: 位置变化前的属性
```


## Source

[`Rush/Utilities/RDCondition.lua:206`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L206)

```lua
function RushDuel.IsPreviousAttribute(card, attr)
    return (card:GetPreviousAttributeOnField() & attr) ~= 0
end
```
