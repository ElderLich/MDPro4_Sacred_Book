# RushDuel.ValueEffectIndesType

Alias: `RD.ValueEffectIndesType`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.ValueEffectIndesType([int self_type], [int opponent_type], [bool ignore]) -> function
```

## Description

Builds the value callback for protection from destruction by card effects. When an effect would destroy the monster, the callback selects the type mask for the responsible player and tests the destroying effect's active type. Rush helpers also call it with nil to inspect the two masks before attaching more protection.

## Parameters

- `self_type` `int` (optional) — Types of effects from the protective effect's owner to block. Defaults to 0.
- `opponent_type` `int` (optional) — Types of effects from the other player to block. Defaults to 0.
- `ignore` `bool` (optional) — When true, an existing protection using this value is omitted from the helper's duplicate-coverage check.

## Returns

- `function`: Value callback (effect, destroying_effect, reason_player). Called with nil it returns ignore, self mask and opponent mask.

## Example

```lua
-- Defender of Dragon Sorcerers (c120120031.lua) gives protection from the opponent's effects.
cm.indval=RD.ValueEffectIndesType(0,TYPE_MONSTER+TYPE_SPELL+TYPE_TRAP)
```

## Source

[`Rush/Utilities/RDValue.lua:108`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDValue.lua#L108)

```lua
function RushDuel.ValueEffectIndesType(self_type, opponent_type, ignore)
    local s_type = self_type or 0
    local o_type = opponent_type or 0
    return function(e, re, rp)
        if e == nil then
            return ignore or false, s_type, o_type
        end
        local op = e:GetOwnerPlayer()
        if rp == op then
            return s_type ~= 0 and re:IsActiveType(s_type)
        else
            return o_type ~= 0 and re:IsActiveType(o_type)
        end
    end
end
```
