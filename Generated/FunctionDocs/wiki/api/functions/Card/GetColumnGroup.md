# Card.GetColumnGroup

## Signature

```lua
Card.GetColumnGroup(Card c) -> Group
```

## Description

Returns a Group containing cards in the same column as c.
This MDPro4/YGOPro binding only takes c. It uses c's current on-field column, including related Monster Zones, Spell & Trap Zones, and Extra Monster Zone column relationships; if c is not on the field, the returned Group is empty.

## Parameters

- `c` `Card`

## Returns

- `Group`

## Source

- [`libcard.cpp:3481`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3481)
- [`Define/def.lua:322`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L322)
