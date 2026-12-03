# RushDuel.IsCanChangePosition

Alias: `RD.IsCanChangePosition`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsCanChangePosition(Card card, [Effect effect], [int player], [int reason]) -> bool
```

## Description

Tests Card.IsCanChangePosition and excludes monsters in Maximum Mode. Use it when gathering candidates. RD.ChangePosition checks the Rush effect-specific protection on resolution, so a candidate can still resist the effect.

## Parameters

- `card` `Card` — Monster to check.
- `effect` `Effect` (optional) — Source effect accepted by the predicate. This implementation only inspects the card.
- `player` `int` (optional) — Acting player accepted for use in card filters.
- `reason` `int` (optional) — Reason mask accepted for use in card filters.

## Returns

- `bool`: Whether the card passes the core capability and Maximum Mode checks.

## Example

```lua
-- Torna the Windweaver (c120105002.lua) passes this filter to its searches.
function cm.posfilter(c,e,tp)
    return RD.IsCanChangePosition(c,e,tp,REASON_EFFECT)
end
```

## Source

[`Rush/Utilities/RDCondition.lua:111`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L111)

```lua
function RushDuel.IsCanChangePosition(card, effect, player, reason)
    if not card:IsCanChangePosition() or RushDuel.IsMaximumMode(card) then
        return false
    end
    return true
end
```
