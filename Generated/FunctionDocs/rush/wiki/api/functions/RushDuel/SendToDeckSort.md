# RushDuel.SendToDeckSort

Alias: `RD.SendToDeckSort`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SendToDeckSort(target, sequence, reason, sort_player)
```

## Description

Places cards at the top or bottom with sort_player choosing the order, including Maximum materials at those destinations. For other sequences it calls Duel.SendtoDeck directly. Returns the operated Group followed by the moved count.

### Upstream source comment

```text
返回卡组并排序
```


## Source

[`Rush/Utilities/RDFunction.lua:163`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFunction.lua#L163)

```lua
function RushDuel.SendToDeckSort(target, sequence, reason, sort_player)
    local g = RushDuel.ToMaximunGroup(target)
    local ct = 0
    if sequence == SEQ_DECKTOP then
        ct = Auxiliary.PlaceCardsOnDeckTop(sort_player, g, reason)
    elseif sequence == SEQ_DECKBOTTOM then
        ct = Auxiliary.PlaceCardsOnDeckBottom(sort_player, g, reason)
    else
        ct = Duel.SendtoDeck(target, nil, sequence, reason)
    end
    local og = Duel.GetOperatedGroup()
    return og, ct
end
```
