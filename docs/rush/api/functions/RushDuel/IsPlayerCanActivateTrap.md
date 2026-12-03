# RushDuel.IsPlayerCanActivateTrap

Alias: `RD.IsPlayerCanActivateTrap`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsPlayerCanActivateTrap(player)
```

## Description

Checks that the player lacks the general Rush Trap-activation prohibition marker. Card-specific activation conditions must still be checked by the calling effect.

### Upstream source comment

```text
条件: 玩家是否能够发动陷阱卡
```


## Source

[`Rush/Utilities/RDCondition.lua:417`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L417)

```lua
function RushDuel.IsPlayerCanActivateTrap(player)
    return not Duel.IsPlayerAffectedByEffect(player, EFFECT_PLAYER_CANNOT_ACTIVATE_TRAP)
end
```

## Used By

[Explore 1 Rush card script referencing `RushDuel.IsPlayerCanActivateTrap`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.IsPlayerCanActivateTrap).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Ensembullfighter the Music Fiend | `120155028` | [Rush/Scripts/c120155028.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120155028.lua) | 1 |

## Script Examples

### Ensembullfighter the Music Fiend (`120155028`)

Source: [Rush/Scripts/c120155028.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120155028.lua)

```lua
function cm.condition(e,tp,eg,ep,ev,re,r,rp)
	return Duel.IsAbleToEnterBP() and RD.IsPlayerCanUseRaceAttack(tp,RACE_WARRIOR)
		and RD.IsPlayerCanActivateTrap(1-tp)
end
cm.cost=RD.CostSendHandToGrave(Card.IsAbleToGraveAsCost,1,1)
```
