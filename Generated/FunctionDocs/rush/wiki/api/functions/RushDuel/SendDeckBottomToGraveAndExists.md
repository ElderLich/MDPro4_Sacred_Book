# RushDuel.SendDeckBottomToGraveAndExists

Alias: `RD.SendDeckBottomToGraveAndExists`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SendDeckBottomToGraveAndExists(player, card_count, filter, count, expect)
```

## Description

Sends up to card_count cards from the bottom of player's Deck to the GY by effect without a shuffle check. Returns whether cards moved and the operated Group passes the optional filter and count.

### Upstream source comment

```text
操作: 从卡组下面把卡送去墓地
```


## Source

[`Rush/Utilities/RDAction.lua:308`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L308)

```lua
function RushDuel.SendDeckBottomToGraveAndExists(player, card_count, filter, count, expect)
    local dg = RushDuel.GetDeckBottomGroup(player, card_count)
    if #dg == 0 then
        return false
    end
    Duel.DisableShuffleCheck()
    return Duel.SendtoGrave(dg, REASON_EFFECT) ~= 0 and RushDuel.IsOperatedGroupExists(filter, count, expect)
end
```
