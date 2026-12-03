# Card.GetFieldID

## Signature

```lua
Card.GetFieldID(Card c) -> int
```

## Description

Returns c's current field ID, the core timestamp assigned when c moved to its current place.
Smaller values are older. The core refreshes this value when the card gains a new field identity, such as entering the field or changing controller. This differs from Card.GetRealFieldID, which tracks the real field ID used by battle-state checks.

## Parameters

- `c` `Card` - Card whose current field ID is returned.

## Returns

- `int` - Current field ID assigned by the core for c's current field identity.

## Source

- [`libcard.cpp:3532`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3532)
- [`Define/def.lua:612`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L612)
