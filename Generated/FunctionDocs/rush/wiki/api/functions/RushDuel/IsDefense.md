# RushDuel.IsDefense

Alias: `RD.IsDefense`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsDefense(Card card, int def) -> bool
```

## Description

Tests the card's current DEF for exact equality. Rush monsters in Maximum Mode fail this check, including a search for 0 DEF.

## Parameters

- `card` `Card` — Candidate whose current DEF is tested.
- `def` `int` — Exact DEF required.

## Returns

- `bool`: Whether the candidate has that DEF outside Maximum Mode.

## Example

```lua
-- Satellite Soldier (c120109027.lua) also requires a face-up Level 6 or lower monster.
return c:IsFaceup() and c:IsLevelBelow(6) and RD.IsDefense(c,1000)
```

## Source

[`Rush/Utilities/RDCondition.lua:91`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L91)

```lua
function RushDuel.IsDefense(card, def)
    return card:IsDefense(def) and not RushDuel.IsMaximumMode(card)
end
```
