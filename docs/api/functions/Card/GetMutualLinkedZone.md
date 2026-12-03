# Card.GetMutualLinkedZone

## Signature

```lua
Card.GetMutualLinkedZone(Card c, [int player]) -> int
```

## Description

Returns the zone mask of c's mutually linked zones, swapped to player viewpoint when a player argument opposite c's controller is supplied.

## Parameters

- `c` `Card`
- `player` `int` optional - default: c:GetControler()

## Returns

- `int`

## Source

- [`libcard.cpp:3478`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3478)
- [`Define/def.lua:304`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L304)

## Guided Examples

Learn how to use this function in context:

- [Link Procedure Guide](/learn/link-procedure)

## Used By

The Standard card-script index contains no direct reference to `Card.GetMutualLinkedZone`.
