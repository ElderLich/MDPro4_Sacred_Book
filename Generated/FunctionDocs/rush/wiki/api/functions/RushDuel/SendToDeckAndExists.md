# RushDuel.SendToDeckAndExists

Alias: `RD.SendToDeckAndExists`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SendToDeckAndExists(Card|Group|Effect target, Effect effect, int player, int reason, [function filter], [int count], [Card|Group|nil expect]) -> bool
```

## Description

Returns eligible cards to their owners' Decks with REASON_EFFECT and SEQ_DECKSHUFFLE. It checks Rush return-to-Deck protection, expands Maximum Mode monsters to include their pieces, then optionally tests the operated Group. Include Card.IsLocation in the filter when a follow-up requires a particular destination.

## Parameters

- `target` `Card|Group|Effect` — Cards to move, or an Effect whose handler supplies the card.
- `effect` `Effect` — Resolving effect checked by Rush return-to-Deck protection.
- `player` `int` — Acting player supplied to protection callbacks.
- `reason` `int` — Reason mask for the Rush protection check. The movement itself uses REASON_EFFECT.
- `filter` `function` (optional) — Predicate on each operated Card.
- `count` `int` (optional) — Minimum matching operated cards when filter is supplied.
- `expect` `Card|Group|nil` (optional) — Cards excluded from that check.

## Returns

- `bool`: Whether the core returned a positive movement count and the optional filter passed.

## Example

```lua
-- The Trinity Dragiastar (c120109031.lua) counts named monsters that reached the Main Deck.
if RD.SendToDeckAndExists(g,e,tp,REASON_EFFECT) then
    local ct=Duel.GetOperatedGroup():FilterCount(cm.exfilter,nil)
    -- Its follow-up can destroy up to ct cards.
end
```

## Source

[`Rush/Utilities/RDAction.lua:372`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L372)

```lua
function RushDuel.SendToDeckAndExists(target, effect, player, reason, filter, count, expect)
    local hints = Group.CreateGroup()
    local group = RushDuel.ToGroup(target):Filter(RushDuel.FilterToDeckTarget, nil, effect, player, reason, hints)
    local g = RushDuel.ToMaximunGroup(group)
    local tc = hints:GetFirst()
    if tc then
        Duel.Hint(HINT_CARD, 0, tc:GetOriginalCode())
    end
    if #g == 0 then
        return false
    end
    return Duel.SendtoDeck(g, nil, SEQ_DECKSHUFFLE, REASON_EFFECT) ~= 0 and RushDuel.IsOperatedGroupExists(filter, count, expect)
end
```
