# RushDuel.CostSendSelfToDeckBottom

Alias: `RD.CostSendSelfToDeckBottom`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendSelfToDeckBottom()
```

## Description

Builds a cost for placing the handler on the bottom of its owner's Deck. The callback checks IsAbleToDeckAsCost, then uses the bottom-ordering helper, including any Maximum components.

### Upstream source comment

```text
代价: 让自己场上表侧表示的这张卡回到卡组下面
```


## Source

[`Rush/Utilities/RDCost.lua:369`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L369)

```lua
function RushDuel.CostSendSelfToDeckBottom()
    return function(e, tp, eg, ep, ev, re, r, rp, chk)
        if chk == 0 then
            return e:GetHandler():IsAbleToDeckAsCost()
        end
        RushDuel.SendToDeckSort(e:GetHandler(), SEQ_DECKBOTTOM, REASON_COST, tp)
        return true
    end
end
```
