# RushDuel.SendDeckTopToBottom

Alias: `RD.SendDeckTopToBottom`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SendDeckTopToBottom(player, count)
```

## Description

Moves the current top card of player's Deck to the bottom count times. Supply a count the Deck can cover.

### Upstream source comment

```text
将玩家卡组最上面的N张卡移到卡组最下面
```


## Source

[`Rush/Utilities/RDFunction.lua:139`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDFunction.lua#L139)

```lua
function RushDuel.SendDeckTopToBottom(player, count)
    for i = 1, count do
        Duel.MoveSequence(Duel.GetDecktopGroup(player, 1):GetFirst(), 1)
    end
end
```
