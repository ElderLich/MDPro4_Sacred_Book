# RushDuel.IsPlayerCanActivateTrapBattle

Alias: `RD.IsPlayerCanActivateTrapBattle`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsPlayerCanActivateTrapBattle(player)
```

## Description

Requires the absence of both the general Trap-activation marker and the separate Battle Phase Trap prohibition. The caller supplies the timing context.

### Upstream source comment

```text
条件: 玩家是否能够在战斗阶段发动陷阱卡
```


## Source

[`Rush/Utilities/RDCondition.lua:421`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L421)

```lua
function RushDuel.IsPlayerCanActivateTrapBattle(player)
    return RushDuel.IsPlayerCanActivateTrap(player) and not Duel.IsPlayerAffectedByEffect(player, EFFECT_PLAYER_CANNOT_ACTIVATE_TRAP_BATTLE)
end
```

## Used By

[Explore 1 Rush card script referencing `RushDuel.IsPlayerCanActivateTrapBattle`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.IsPlayerCanActivateTrapBattle).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Dark Matter Jelly | `120261022` | [Rush/Scripts/c120261022.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120261022.lua) | 1 |

## Script Examples

### Dark Matter Jelly (`120261022`)

Source: [Rush/Scripts/c120261022.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120261022.lua)

```lua
function cm.target(e,tp,eg,ep,ev,re,r,rp,chk)
	local c=e:GetHandler()
	if chk==0 then return RD.IsPlayerCanActivateTrapBattle(1-tp) and RD.IsCanChangePosition(c,e,tp,REASON_EFFECT) and c:IsCanTurnSet() end
	Duel.SetOperationInfo(0,CATEGORY_POSITION,c,1,0,0)
end
```
