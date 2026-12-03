# RushDuel.AttachEffectIndes

Alias: `RD.AttachEffectIndes`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AttachEffectIndes(Effect e, Card card, int|function value, [int desc], [int reset], [bool forced]) -> Effect
```

## Description

Registers protection from effect destruction on one card. The source effect's handler player becomes the owner player for the self/opponent masks. The FLAG_ATTACH_EFFECT label lets later grants compare this protection with existing ones.

## Parameters

- `e` `Effect` — Resolving source effect.
- `card` `Card` — Monster receiving protection.
- `value` `int|function` — Use 1 for blanket protection, or a callback from RD.ValueEffectIndesType for specific effects.
- `desc` `int` (optional) — Client hint description identifier. Pass nil to omit the hint.
- `reset` `int` (optional) — Duration of the applied effect.
- `forced` `bool` (optional) — Passed to Card.RegisterEffect when attaching the effect.

## Returns

- `Effect`: Registered protection effect.

## Example

```lua
-- Defender of Dragon Sorcerers (c120120031.lua) protects its selected monster through the End Phase.
RD.AttachEffectIndes(e,g:GetFirst(),cm.indval,aux.Stringid(m,2),
    RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END)
```

## Source

[`Rush/Utilities/RDAttach.lua:79`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L79)

```lua
function RushDuel.AttachEffectIndes(e, card, value, desc, reset, forced)
    local attach = RushDuel.CreateSingleEffect(e, desc, card, EFFECT_INDESTRUCTABLE_EFFECT, value, reset, forced)
    attach:SetOwnerPlayer(e:GetHandlerPlayer())
    return attach
end
```
