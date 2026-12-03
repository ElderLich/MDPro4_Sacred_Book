# RushDuel.IsAnnounceType

Alias: `RD.IsAnnounceType`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsAnnounceType(card)
```

## Description

Compares the card's type with the current chain link's target parameter. The Rush announcement uses 0 for Monster, 1 for Spell and 2 for Trap.

### Upstream source comment

```text
条件: 是宣言的种类
```


## Source

[`Rush/Utilities/RDCondition.lua:86`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L86)

```lua
function RushDuel.IsAnnounceType(card)
    local announce = Duel.GetChainInfo(0, CHAININFO_TARGET_PARAM)
    return (announce == 0 and card:IsType(TYPE_MONSTER)) or (announce == 1 and card:IsType(TYPE_SPELL)) or (announce == 2 and card:IsType(TYPE_TRAP))
end
```
