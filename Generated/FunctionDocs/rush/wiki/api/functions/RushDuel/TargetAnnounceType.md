# RushDuel.TargetAnnounceType

Alias: `RD.TargetAnnounceType`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.TargetAnnounceType(player)
```

## Description

Asks the player to declare Monster, Spell or Trap with Duel.AnnounceType, then stores its result in the current chain link's target parameter for filters such as RD.IsAnnounceType.

### Upstream source comment

```text
对玩家效果: 宣言卡片的种类（怪兽·魔法·陷阱）
```


## Source

[`Rush/Utilities/RDTarget.lua:29`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDTarget.lua#L29)

```lua
function RushDuel.TargetAnnounceType(player)
    Duel.SetTargetParam(Duel.AnnounceType(player))
end
```
