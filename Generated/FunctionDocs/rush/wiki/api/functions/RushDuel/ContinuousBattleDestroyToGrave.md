# RushDuel.ContinuousBattleDestroyToGrave

Alias: `RD.ContinuousBattleDestroyToGrave`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.ContinuousBattleDestroyToGrave(card, condition, operation, register)
```

## Description

Builds a continuous battle-destruction effect that calls operation with the destroyed monster as its last argument. Returns the effect and registers it unless register is false.

### Upstream source comment

```text
永续效果: 战斗破坏怪兽送去墓地时的处理
```


## Source

[`Rush/Utilities/RDContinuous.lua:85`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDContinuous.lua#L85)

```lua
function RushDuel.ContinuousBattleDestroyToGrave(card, condition, operation, register)
    local e1 = Effect.CreateEffect(card)
    e1:SetType(EFFECT_TYPE_SINGLE + EFFECT_TYPE_CONTINUOUS)
    e1:SetCode(EVENT_BATTLE_DESTROYING)
    e1:SetCondition(RushDuel.BattleDestroyToGraveCondition(condition))
    e1:SetOperation(RushDuel.BattleDestroyToGraveOperation(operation))
    if register ~= false then
        card:RegisterEffect(e1)
    end
    return e1
end
```
