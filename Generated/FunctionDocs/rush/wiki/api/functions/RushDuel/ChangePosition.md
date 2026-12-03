# RushDuel.ChangePosition

Alias: `RD.ChangePosition`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.ChangePosition(Card|Group|Effect target, Effect effect, int player, int reason, [int pos]) -> int
```

## Description

Changes battle position during resolution after filtering cards protected by the Rush EFFECT_CANNOT_CHANGE_POSITION_EFFECT marker. With pos omitted, Attack Position goes to face-up Defense and Defense Position goes to face-up Attack. Use pos for a specific destination. Use RD.IsCanChangePosition when selecting candidates to exclude Maximum Mode.

## Parameters

- `target` `Card|Group|Effect` — Cards to change, or an Effect whose handler supplies the card.
- `effect` `Effect` — Resolving effect passed to protection callbacks.
- `player` `int` — Acting player passed to protection callbacks.
- `reason` `int` — Reason mask passed to protection callbacks.
- `pos` `int` (optional) — Explicit destination such as POS_FACEUP_ATTACK.

## Returns

- `int`: Count returned by Duel.ChangePosition, or 0 if all cards were filtered out.

## Example

```lua
-- Unknown Flyleon (c120109013.lua) selects a face-down monster and turns it to Attack.
RD.ChangePosition(g,e,tp,REASON_EFFECT,POS_FACEUP_ATTACK)
```

## Source

[`Rush/Utilities/RDAction.lua:236`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L236)

::: details Read the full Lua implementation

```lua
function RushDuel.ChangePosition(target, effect, player, reason, pos)
    local hints = Group.CreateGroup()
    local group = RushDuel.ToGroup(target):Filter(RushDuel.FilterChangePositionTarget, nil, effect, player, reason, hints)
    local tc = hints:GetFirst()
    if tc then
        Duel.Hint(HINT_CARD, 0, tc:GetOriginalCode())
    end
    if group:GetCount() > 0 then
        if pos == nil then
            return Duel.ChangePosition(group, POS_FACEUP_DEFENSE, POS_FACEUP_DEFENSE, POS_FACEUP_ATTACK, POS_FACEUP_ATTACK)
        else
            return Duel.ChangePosition(group, pos)
        end
    else
        return 0
    end
end
```

:::
