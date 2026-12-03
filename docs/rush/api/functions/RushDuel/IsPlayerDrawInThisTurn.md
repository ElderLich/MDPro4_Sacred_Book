# RushDuel.IsPlayerDrawInThisTurn

Alias: `RD.IsPlayerDrawInThisTurn`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsPlayerDrawInThisTurn(player)
```

## Description

Tests the player's FLAG_HAS_DRAW_IN_TURN marker, registered on EVENT_DRAW and cleared at the End Phase.

### Upstream source comment

```text
条件: 玩家在这个回合有抽卡
```


## Source

[`Rush/Utilities/RDCondition.lua:77`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L77)

```lua
function RushDuel.IsPlayerDrawInThisTurn(player)
    return Duel.GetFlagEffect(player, FLAG_HAS_DRAW_IN_TURN) ~= 0
end
```

## Used By

[Explore 1 Rush card script referencing `RushDuel.IsPlayerDrawInThisTurn`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.IsPlayerDrawInThisTurn).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Fadronir the Wicked | `120294034` | [Rush/Scripts/c120294034.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120294034.lua) | 1 |

## Script Examples

### Fadronir the Wicked (`120294034`)

Source: [Rush/Scripts/c120294034.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120294034.lua)

```lua
end
function cm.condition(e,tp,eg,ep,ev,re,r,rp)
	return RD.IsPlayerDrawInThisTurn(1-tp)
end
cm.cost=RD.CostSendMZoneToGrave(cm.costfilter,1,1,false)
```
