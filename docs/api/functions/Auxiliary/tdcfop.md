# Auxiliary.tdcfop

## Signature

```lua
Auxiliary.tdcfop(Card c) -> function
```

## Description

Alias for Auxiliary.ContactFusionSendToDeck.
Returns a Contact Fusion material operation that reveals face-down materials when needed, hints Graveyard/banished materials, and shuffles all materials into the Deck as cost.

## Related Functions

- [Auxiliary.ContactFusionSendToDeck](/api/functions/Auxiliary/ContactFusionSendToDeck)
- [Auxiliary.AddContactFusionProcedure](/api/functions/Auxiliary/AddContactFusionProcedure)

## Parameters

- `c` `Card`

## Returns

- `function` - Material operation that shuffles materials into the Deck.

## Source

- [`Utilities/procedure.lua:1742`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/procedure.lua#L1742)
- [`Utilities/procedure.lua:1729`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/procedure.lua#L1729)

## Used By

The Standard card-script index contains no direct reference to `Auxiliary.tdcfop`.
