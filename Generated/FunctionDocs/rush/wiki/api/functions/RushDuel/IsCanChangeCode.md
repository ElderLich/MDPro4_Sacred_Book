# RushDuel.IsCanChangeCode

Alias: `RD.IsCanChangeCode`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsCanChangeCode(card, code)
```

## Description

Returns true when the card's current code does not match the proposed code. Use it to filter name changes that would actually give the card a different name.

### Upstream source comment

```text
条件: 可以改变卡名
```


## Source

[`Rush/Utilities/RDCondition.lua:118`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L118)

```lua
function RushDuel.IsCanChangeCode(card, code)
    return not card:IsCode(code)
end
```
