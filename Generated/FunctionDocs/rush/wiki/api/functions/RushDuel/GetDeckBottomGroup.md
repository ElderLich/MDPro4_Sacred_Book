# RushDuel.GetDeckBottomGroup

Alias: `RD.GetDeckBottomGroup`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.GetDeckBottomGroup(player, count)
```

## Description

Returns up to count cards from the bottom of player's Deck by removing the other cards from a temporary Group. Leaves the Deck order intact.

### Upstream source comment

```text
获取卡组底的N张卡
```


## Source

[`Rush/Utilities/RDFunction.lua:152`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFunction.lua#L152)

```lua
function RushDuel.GetDeckBottomGroup(player, count)
    local dg = Duel.GetFieldGroup(player, LOCATION_DECK, 0)
    local ct = #dg
    if (count < ct) then
        local top = Duel.GetDecktopGroup(player, ct - count)
        dg:Sub(top)
    end
    return dg
end
```
