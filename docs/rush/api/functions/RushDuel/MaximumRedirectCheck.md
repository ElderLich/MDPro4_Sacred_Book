# RushDuel.MaximumRedirectCheck

Alias: `RD.MaximumRedirectCheck`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.MaximumRedirectCheck(any e, any tp, any eg, any ep, any ev, any re, any r, any rp) -> any
```

## Description

Rush Duel helper declared in `RDMaximum.lua`. Its argument names are extracted from the pinned source; parameter and return types have not yet been reviewed.

### Upstream source comment

```text
极大怪兽重定向
```

## Parameters

- `e` `any`: Type and behavior are not yet reviewed; see the source.
- `tp` `any`: Type and behavior are not yet reviewed; see the source.
- `eg` `any`: Type and behavior are not yet reviewed; see the source.
- `ep` `any`: Type and behavior are not yet reviewed; see the source.
- `ev` `any`: Type and behavior are not yet reviewed; see the source.
- `re` `any`: Type and behavior are not yet reviewed; see the source.
- `r` `any`: Type and behavior are not yet reviewed; see the source.
- `rp` `any`: Type and behavior are not yet reviewed; see the source.

## Returns

- `any`: Return contract has not been reviewed; inspect the source below.

## Source

`Rush/Utilities/RDMaximum.lua:139`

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

Generated from the local `Rush/Scripts/` folder and `rush_cards.cdb`.

No indexed local card script currently calls this function.

This can mean the function is unused in the current script set, is only called through an alias, or is available for future/manual scripts.
