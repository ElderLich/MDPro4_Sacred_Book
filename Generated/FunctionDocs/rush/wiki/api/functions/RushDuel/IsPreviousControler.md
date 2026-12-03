# RushDuel.IsPreviousControler

Alias: `RD.IsPreviousControler`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsPreviousControler(card, player)
```

## Description

Compares GetPreviousControler() with the requested player. Use the spelling Controler when looking up this Rush helper.

### Upstream source comment

```text
条件: 位置变化前的控制者
```


## Source

[`Rush/Utilities/RDCondition.lua:194`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L194)

```lua
function RushDuel.IsPreviousControler(card, player)
    return card:GetPreviousControler() == player
end
```
