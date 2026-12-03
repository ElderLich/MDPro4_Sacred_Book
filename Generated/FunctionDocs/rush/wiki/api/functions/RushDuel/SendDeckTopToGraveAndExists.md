# RushDuel.SendDeckTopToGraveAndExists

Alias: `RD.SendDeckTopToGraveAndExists`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SendDeckTopToGraveAndExists(int player, int card_count, [function filter], [int count], [Card|Group|nil expect]) -> bool
```

## Description

Sends the top card_count cards of player's Deck to the GY with Duel.DiscardDeck and REASON_EFFECT. A positive movement count enables the optional check on Duel.GetOperatedGroup(). Include a location test in filter when the follow-up specifically requires arrival in the GY.

## Parameters

- `player` `int` — Player whose Deck supplies the cards.
- `card_count` `int` — Number of cards to send.
- `filter` `function` (optional) — Predicate on the operated cards. Omit it when any positive movement count suffices.
- `count` `int` (optional) — Minimum matching operated cards. Supply this when using filter.
- `expect` `Card|Group|nil` (optional) — Card or Group excluded from that check.

## Returns

- `bool`: Whether any cards were moved and the optional operated-group check passed.

## Example

```lua
-- Harpie Cielo (c120102003.lua) offers a follow-up if the operated cards contain a listed Harpie.
if RD.SendDeckTopToGraveAndExists(tp,3,cm.exfilter,1,nil) then
    -- Offer the card's recovery effect.
end
```

## Source

[`Rush/Utilities/RDAction.lua:304`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L304)

```lua
function RushDuel.SendDeckTopToGraveAndExists(player, card_count, filter, count, expect)
    return Duel.DiscardDeck(player, card_count, REASON_EFFECT) ~= 0 and RushDuel.IsOperatedGroupExists(filter, count, expect)
end
```
