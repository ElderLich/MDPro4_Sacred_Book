# RushDuel.CreateOnlyThatAttackEffect

Alias: `RD.CreateOnlyThatAttackEffect`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CreateOnlyThatAttackEffect(e, card, code, player, s_range, o_range, reset)
```

## Description

Marks the specified card and prevents other affected monsters from declaring attacks. The exception follows that marked instance through being Set and ends when its flags reset.

### Upstream source comment

```text
创建限制: 只能用那只进行攻击
```


## Source

[`Rush/Utilities/RDLimit.lua:252`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDLimit.lua#L252)

::: details Read the full Lua implementation

```lua
function RushDuel.CreateOnlyThatAttackEffect(e, card, code, player, s_range, o_range, reset)
    local flag = card:GetFieldID()
    local e1 = Effect.CreateEffect(e:GetHandler())
    e1:SetType(EFFECT_TYPE_FIELD)
    e1:SetCode(EFFECT_CANNOT_ATTACK_ANNOUNCE)
    e1:SetProperty(EFFECT_FLAG_IGNORE_IMMUNE)
    e1:SetLabelObject(card)
    e1:SetTargetRange(s_range, o_range)
    e1:SetTarget(function(e, c)
        return not (c == e:GetLabelObject() and c:GetFlagEffect(code) ~= 0 and c:GetFlagEffect(flag) ~= 0)
    end)
    e1:SetReset(reset)
    Duel.RegisterEffect(e1, player)
    card:RegisterFlagEffect(code, RESET_EVENT + RESETS_STANDARD - RESET_TURN_SET + reset, 0, 1)
    card:RegisterFlagEffect(flag, RESET_EVENT + RESETS_STANDARD - RESET_TURN_SET + reset, 0, 1)
end
```

:::

## Used By

[Explore 1 Rush card script referencing `RushDuel.CreateOnlyThatAttackEffect`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.CreateOnlyThatAttackEffect).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Void Dust Fusion | `120277052` | [Rush/Scripts/c120277052.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120277052.lua) | 1 |

## Script Examples

### Void Dust Fusion (`120277052`)

Source: [Rush/Scripts/c120277052.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120277052.lua)

```lua
function cm.operation(e,tp,eg,ep,ev,re,r,rp,mat,fc)
	RD.CreateHintEffect(e,aux.Stringid(m,1),tp,1,0,RESET_PHASE+PHASE_END)
	RD.CreateOnlyThatAttackEffect(e,fc,20277052,tp,LOCATION_MZONE,0,RESET_PHASE+PHASE_END)
end
```
