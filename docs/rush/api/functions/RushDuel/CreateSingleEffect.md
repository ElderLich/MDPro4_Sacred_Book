# RushDuel.CreateSingleEffect

Alias: `RD.CreateSingleEffect`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CreateSingleEffect(e, desc, card, code, value, reset, forced)
```

## Description

Registers and returns a single effect on card, owned by e's handler and labeled FLAG_ATTACH_EFFECT for later lookup. Optional desc shows a client hint. Value and reset are applied when supplied.

### Upstream source comment

```text
创建效果: Buff类效果
```


## Source

[`Rush/Utilities/RDBase.lua:176`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDBase.lua#L176)

::: details Read the full Lua implementation

```lua
function RushDuel.CreateSingleEffect(e, desc, card, code, value, reset, forced)
    local e1 = Effect.CreateEffect(e:GetHandler())
    e1:SetType(EFFECT_TYPE_SINGLE)
    e1:SetCode(code)
    if desc ~= nil then
        e1:SetDescription(desc)
        e1:SetProperty(EFFECT_FLAG_CLIENT_HINT)
    end
    e1:SetLabel(FLAG_ATTACH_EFFECT)
    if value ~= nil then
        e1:SetValue(value)
    end
    if reset ~= nil then
        e1:SetReset(reset)
    end
    card:RegisterEffect(e1, forced)
    return e1
end
```

:::

## Used By

The Rush library uses this helper inside [`RushDuel.AttachAtkDef`](/rush/api/functions/RushDuel/AttachAtkDef).

```lua
RushDuel.CreateSingleEffect(e, nil, card, EFFECT_UPDATE_ATTACK, atk, reset, forced)
```

[Read the call in RDAttach.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L7)

Also used by [`RushDuel.AttachLevel`](/rush/api/functions/RushDuel/AttachLevel), [`RushDuel.AttachDirectAttack`](/rush/api/functions/RushDuel/AttachDirectAttack), [`RushDuel.AttachPierce`](/rush/api/functions/RushDuel/AttachPierce), [`RushDuel.AttachExtraAttack`](/rush/api/functions/RushDuel/AttachExtraAttack), [`RushDuel.AttachExtraAttackMonster`](/rush/api/functions/RushDuel/AttachExtraAttackMonster), [`RushDuel.AttachAttackAll`](/rush/api/functions/RushDuel/AttachAttackAll), [`RushDuel.AttachBattleRedirect`](/rush/api/functions/RushDuel/AttachBattleRedirect), [`RushDuel.AttachDoubleTribute`](/rush/api/functions/RushDuel/AttachDoubleTribute), [`RushDuel.AttachTripleTribute`](/rush/api/functions/RushDuel/AttachTripleTribute), [`RushDuel.AttachBattleIndes`](/rush/api/functions/RushDuel/AttachBattleIndes), [`RushDuel.AttachEffectIndes`](/rush/api/functions/RushDuel/AttachEffectIndes), [`RushDuel.AttachIndesCount`](/rush/api/functions/RushDuel/AttachIndesCount), [`RushDuel.AttachCannotToHandEffect`](/rush/api/functions/RushDuel/AttachCannotToHandEffect), [`RushDuel.AttachCannotToDeckEffect`](/rush/api/functions/RushDuel/AttachCannotToDeckEffect), [`RushDuel.AttachAvoidBattleDamage`](/rush/api/functions/RushDuel/AttachAvoidBattleDamage), [`RushDuel.AttachNoBattleDamage`](/rush/api/functions/RushDuel/AttachNoBattleDamage), [`RushDuel.AttachAttackNotChainTrap`](/rush/api/functions/RushDuel/AttachAttackNotChainTrap), [`RushDuel.AttachCannotAttack`](/rush/api/functions/RushDuel/AttachCannotAttack), [`RushDuel.AttachCannotDirectAttack`](/rush/api/functions/RushDuel/AttachCannotDirectAttack), [`RushDuel.AttachCannotSelectBattleTarget`](/rush/api/functions/RushDuel/AttachCannotSelectBattleTarget), [`RushDuel.AttachCannotTribute`](/rush/api/functions/RushDuel/AttachCannotTribute), [`RushDuel.AttachCannotBeFusionMaterial`](/rush/api/functions/RushDuel/AttachCannotBeFusionMaterial), [`RushDuel.AttachCannotBeRitualMaterial`](/rush/api/functions/RushDuel/AttachCannotBeRitualMaterial), [`RushDuel.AttachCannotTrigger`](/rush/api/functions/RushDuel/AttachCannotTrigger), [`RushDuel.AttachDisableContinuous`](/rush/api/functions/RushDuel/AttachDisableContinuous), [`RushDuel.SetBaseAtkDef`](/rush/api/functions/RushDuel/SetBaseAtkDef), [`RushDuel.SwapBaseAtkDef`](/rush/api/functions/RushDuel/SwapBaseAtkDef), [`RushDuel.SwapAtkDef`](/rush/api/functions/RushDuel/SwapAtkDef), [`RushDuel.ChangeAttribute`](/rush/api/functions/RushDuel/ChangeAttribute), [`RushDuel.ChangeRace`](/rush/api/functions/RushDuel/ChangeRace), [`RushDuel.ChangeCode`](/rush/api/functions/RushDuel/ChangeCode), [`RushDuel.CopyCode`](/rush/api/functions/RushDuel/CopyCode).
