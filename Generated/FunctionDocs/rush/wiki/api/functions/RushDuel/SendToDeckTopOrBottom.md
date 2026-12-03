# RushDuel.SendToDeckTopOrBottom

Alias: `RD.SendToDeckTopOrBottom`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SendToDeckTopOrBottom(target, effect, player, reason, top_desc, bottom_desc)
```

## Description

Lets player choose top or bottom placement using the two supplied option descriptions and returns the number moved. Choosing the top also sets that player's pending hand-shuffle flag.

### Upstream source comment

```text
操作: 返回卡组上面或下面 (排序)
```


## Source

[`Rush/Utilities/RDAction.lua:416`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L416)

```lua
function RushDuel.SendToDeckTopOrBottom(target, effect, player, reason, top_desc, bottom_desc)
    local sequence = Duel.SelectOption(player, top_desc, bottom_desc)
    if sequence == 0 then
	    RD.NeedShuffleHand[player + 1] = true
        return RushDuel.SendToDeckTop(target, effect, player, reason)
    else
        return RushDuel.SendToDeckBottom(target, effect, player, reason)
    end
end
```
