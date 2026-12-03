# RushDuel.MaximumRedirectCheck

Alias: `RD.MaximumRedirectCheck`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.MaximumRedirectCheck(e, tp, eg, ep, ev, re, r, rp)
```

## Description

Before a Maximum monster leaves by battle, records its battle opponent's destruction redirect, the other player and the attached pieces for the leave-field operation.

### Upstream source comment

```text
极大怪兽重定向
```


## Source

[`Rush/Utilities/RDMaximum.lua:139`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDMaximum.lua#L139)

```lua
function RushDuel.MaximumRedirectCheck(e, tp, eg, ep, ev, re, r, rp)
    local c = e:GetHandler()
    local bc = c:GetBattleTarget()
    e:SetLabel(0)
    if c:IsReason(REASON_BATTLE) and bc then
        local effects = {bc:IsHasEffect(EFFECT_BATTLE_DESTROY_REDIRECT)}
        for i, effect in ipairs(effects) do
            local value = effect:GetValue()
            local og = c:GetOverlayGroup()
            og:KeepAlive()
            e:SetLabel(value, 1 - tp)
            e:SetLabelObject(og)
        end
    end
end
```

## Used By

The Rush library uses this helper inside [`RushDuel.AddMaximumProcedure`](/rush/api/functions/RushDuel/AddMaximumProcedure).

```lua
e3:SetOperation(RushDuel.MaximumRedirectCheck)
```

[Read the call in RDMaximum.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDMaximum.lua#L74)
