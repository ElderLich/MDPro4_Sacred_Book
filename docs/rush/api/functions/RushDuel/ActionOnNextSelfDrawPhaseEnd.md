# RushDuel.ActionOnNextSelfDrawPhaseEnd

Alias: `RD.ActionOnNextSelfDrawPhaseEnd`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.ActionOnNextSelfDrawPhaseEnd(any hint, any e, any player, any operation) -> any
```

## Description

Rush Duel helper declared in `RDAction.lua`. Its argument names are extracted from the pinned source; parameter and return types have not yet been reviewed.

### Upstream source comment

```text
下次自己的抽卡阶段结束时追加处理
```

## Parameters

- `hint` `any`: Type and behavior are not yet reviewed; see the source.
- `e` `any`: Type and behavior are not yet reviewed; see the source.
- `player` `any`: Type and behavior are not yet reviewed; see the source.
- `operation` `any`: Type and behavior are not yet reviewed; see the source.

## Returns

- `any`: Return contract has not been reviewed; inspect the source below.

## Source

`Rush/Utilities/RDAction.lua:627`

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

## Used By

Generated from the local `Rush/Scripts/` folder and `rush_cards.cdb`.

- Detected in **1** indexed script(s).
- Search this function in the [Script Explorer](/tools/script-explorer?format=rush&mode=code&q=RushDuel.ActionOnNextSelfDrawPhaseEnd) with `RushDuel.ActionOnNextSelfDrawPhaseEnd`.

| Card | ID | Script | Detected Calls |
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
