# RushDuel.IsCanAttachEffectIndes

Alias: `RD.IsCanAttachEffectIndes`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsCanAttachEffectIndes(Card card, int player, function value) -> bool
```

## Description

Checks whether the proposed value would add a new type of destruction protection to the card. Only protections labeled FLAG_ATTACH_EFFECT are compared. An existing blanket value of 1 blocks another grant. Use this check in the selection filter before RD.AttachEffectIndes.

## Parameters

- `card` `Card` — Candidate receiving protection.
- `player` `int` — Acting player supplied by the card script. The comparison uses the effects' handler and owner players.
- `value` `function` — Value callback from RD.ValueEffectIndesType, callable with nil to inspect the masks.

## Returns

- `bool`: Whether either of the proposed type masks adds coverage.

## Example

```lua
-- Defender of Dragon Sorcerers (c120120031.lua) checks the value it will apply.
function cm.filter(c,tp)
    return RD.IsCanAttachEffectIndes(c,tp,cm.indval)
end
```

## Source

[`Rush/Utilities/RDCondition.lua:320`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L320)

```lua
function RushDuel.IsCanAttachEffectIndes(card, player, value)
    local effects = RushDuel.GetAttachEffects(card, EFFECT_INDESTRUCTABLE_EFFECT)
    return RushDuel.CheckValueEffectIndesType(player, effects, value)
end
```
