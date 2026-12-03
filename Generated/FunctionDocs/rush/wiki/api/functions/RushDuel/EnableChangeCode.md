# RushDuel.EnableChangeCode

Alias: `RD.EnableChangeCode`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.EnableChangeCode(Card c, int code, [int location], [function condition]) -> Effect
```

## Description

Registers a single-range EFFECT_CHANGE_CODE and adds the referenced passcode to the card's mention list. The chosen name applies while the card occupies the specified range and its optional condition holds.

## Parameters

- `c` `Card` — Card whose name changes.
- `code` `int` — Replacement passcode.
- `location` `int` (optional) — Active locations. Defaults to the Monster Zone for an originally printed monster, otherwise the Spell &amp; Trap Zone.
- `condition` `function` (optional) — Condition for the single effect.

## Returns

- `Effect`: Registered name-changing effect, suitable for RD.AddContinuousEffect.

## Example

```lua
-- Proto-Cyber Dragon (c120231026.lua) uses Cyber Dragon's name in the Monster Zone.
RD.AddContinuousEffect(c,RD.EnableChangeCode(c,list[1]))
```

## Source

[`Rush/Utilities/RDLegend.lua:46`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDLegend.lua#L46)

```lua
function RushDuel.EnableChangeCode(c, code, location, condition)
    Auxiliary.AddCodeList(c, code)
    local loc = c:GetOriginalType() & TYPE_MONSTER ~= 0 and LOCATION_MZONE or LOCATION_SZONE
    local e1 = Effect.CreateEffect(c)
    e1:SetType(EFFECT_TYPE_SINGLE)
    e1:SetCode(EFFECT_CHANGE_CODE)
    e1:SetProperty(EFFECT_FLAG_SINGLE_RANGE)
    e1:SetRange(location or loc)
    if condition ~= nil then
        e1:SetCondition(condition)
    end
    e1:SetValue(code)
    c:RegisterEffect(e1)
    return e1
end
```
