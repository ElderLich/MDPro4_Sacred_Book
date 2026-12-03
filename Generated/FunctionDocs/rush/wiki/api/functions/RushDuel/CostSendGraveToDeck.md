# RushDuel.CostSendGraveToDeck

Alias: `RD.CostSendGraveToDeck`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendGraveToDeck(function filter, int|function min, int|function max, [function set_label_before], [function set_object_before], [function set_label_after], [function set_object_after]) -> function
```

## Description

Builds an activation cost that returns selected cards from the player's GY to the Deck with REASON_COST. The legality check counts cards passing filter. Include the appropriate cost-movement predicate there. Payment confirms the selection to the opponent and uses SEQ_DECKSHUFFLE.

## Parameters

- `filter` `function` — Receives card, e, tp, eg, ep, ev, re, r, rp.
- `min` `int|function` — Minimum count, or callback evaluated with the cost arguments and chk.
- `max` `int|function` — Maximum count, or callback evaluated with the same arguments.
- `set_label_before` `function` (optional) — Receives the selected Group and supplies the Effect label before movement.
- `set_object_before` `function` (optional) — Receives the selected Group and supplies the label object before movement.
- `set_label_after` `function` (optional) — Receives the operated Group and supplies the Effect label after movement.
- `set_object_after` `function` (optional) — Receives the operated Group and supplies the label object after movement.

## Returns

- `function`: Cost callback for Effect.SetCost. It tests the minimum at chk==0 and performs selection and movement when paying.

## Example

```lua
-- Dark Revelation (c120105013.lua) must return exactly four eligible Spellcasters.
function cm.costfilter(c)
    return c:IsRace(RACE_SPELLCASTER) and c:IsAbleToDeckOrExtraAsCost()
end
cm.cost=RD.CostSendGraveToDeck(cm.costfilter,4,4)
```

## Source

[`Rush/Utilities/RDCost.lua:443`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L443)

```lua
function RushDuel.CostSendGraveToDeck(filter, min, max, set_label_before, set_object_before, set_label_after,
    set_object_after)
    return RushDuel.CostSendMatchToDeckSort(filter, LOCATION_GRAVE, min, max, false, SEQ_DECKSHUFFLE, false, true,
        set_label_before, set_object_before, set_label_after, set_object_after)
end
```
