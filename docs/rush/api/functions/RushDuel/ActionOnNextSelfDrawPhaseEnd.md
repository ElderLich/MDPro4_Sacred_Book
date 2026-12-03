# RushDuel.ActionOnNextSelfDrawPhaseEnd

Alias: `RD.ActionOnNextSelfDrawPhaseEnd`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.ActionOnNextSelfDrawPhaseEnd(hint, e, player, operation)
```

## Description

Shows a player hint and schedules operation for the end of that player's next Draw Phase. The listener passes the usual event arguments and resets after running.

### Upstream source comment

```text
下次自己的抽卡阶段结束时追加处理
```


## Source

[`Rush/Utilities/RDAction.lua:627`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L627)

::: details Read the full Lua implementation

```lua
function RushDuel.ActionOnNextSelfDrawPhaseEnd(hint, e, player, operation)
    RushDuel.CreateHintEffect(e, hint, player, 1, 0, RESET_PHASE + PHASE_DRAW + RESET_SELF_TURN)
    local e1 = Effect.CreateEffect(e:GetHandler())
    e1:SetType(EFFECT_TYPE_FIELD + EFFECT_TYPE_CONTINUOUS)
    e1:SetCode(EVENT_PHASE + PHASE_DRAW)
    e1:SetCountLimit(1)
    e1:SetCondition(function (e, tp, eg, ep, ev, re, r, rp)
        return Duel.GetTurnPlayer() == tp
    end)
    e1:SetOperation(function (e, tp, eg, ep, ev, re, r, rp)
        operation(e, tp, eg, ep, ev, re, r, rp)
        e:Reset()
    end)
    e1:SetReset(RESET_PHASE + PHASE_DRAW + RESET_SELF_TURN)
    Duel.RegisterEffect(e1, player)
end
```

:::

## Used By

[Explore 1 Rush card script referencing `RushDuel.ActionOnNextSelfDrawPhaseEnd`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.ActionOnNextSelfDrawPhaseEnd).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Card 120313019 | `120313019` | [Rush/Scripts/c120313019.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120313019.lua) | 1 |

## Script Examples

### Card 120313019 (`120313019`)

Source: [Rush/Scripts/c120313019.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120313019.lua)

```lua
	RD.CreateCannotActivateSameCodeEffect(e,aux.Stringid(m,4),m,tp,list[1])
	--Special Summon
	RD.ActionOnNextSelfDrawPhaseEnd(aux.Stringid(m,5),e,tp,cm.spop)
end
function cm.spop(e,tp,eg,ep,ev,re,r,rp)
```
