# RushDuel.IsHasContinuousEffect

Alias: `RD.IsHasContinuousEffect`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsHasContinuousEffect(Card card) -> table|nil
```

## Description

Looks up continuous effects recorded with RD.AddContinuousEffect. For a monster in Maximum Mode the lookup also checks its attached components. Use the returned table as a truthy value in filters.

## Parameters

- `card` `Card` — Monster being checked.

## Returns

- `table|nil`: Recorded effect list, or nil when neither the card nor its Maximum components have one.

## Example

```lua
-- Ancient Gear Tyranno (c120271005.lua) looks for an EARTH Machine with a Continuous Effect.
return c:IsFaceup() and RD.IsHasContinuousEffect(c)
    and c:IsAttribute(ATTRIBUTE_EARTH) and c:IsRace(RACE_MACHINE)
```

## Source

[`Rush/Utilities/RDCondition.lua:134`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L134)

```lua
function RushDuel.IsHasContinuousEffect(card)
    local has_effect = card.continuous_effect
    if RushDuel.IsMaximumMode(card) then
        card:GetOverlayGroup():ForEach(function(tc)
            has_effect = has_effect or tc.continuous_effect
        end)
    end
    return has_effect
end
```
