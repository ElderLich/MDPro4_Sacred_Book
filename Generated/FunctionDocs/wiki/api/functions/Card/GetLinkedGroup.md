# Card.GetLinkedGroup

## Signature

```lua
Card.GetLinkedGroup(Card c) -> Group
```

## Description

Returns the cards currently occupying zones linked by c.
Use this when an effect cares about the actual cards in zones pointed to by c's Link Markers.

## Parameters

- `c` `Card`

## Returns

- `Group` - Cards currently in c's linked zones.

## Source

- [`libcard.cpp:3473`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3473)
- [`Define/def.lua:277`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L277)
