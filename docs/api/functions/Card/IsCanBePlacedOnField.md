# Card.IsCanBePlacedOnField

## Signature

```lua
Card.IsCanBePlacedOnField(Card c, [int toplayer], [int tolocation]) -> bool
```

## Description

Checks whether c can be placed onto the target player's field.
Returns false if the target player is invalid, c is forbidden, or placing c there would violate uniqueness checks.

## Parameters

- `c` `Card`
- `toplayer` `int` optional - Target player. Defaults to the current reason player.
- `tolocation` `int` optional - Target location. Defaults to LOCATION_SZONE.

## Returns

- `bool` - true if c can be placed on that player's field.

## Source

- [`libcard.cpp:3641`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3641)
- [`Define/def.lua:1640`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1640)

## Used By

The Standard card-script index contains no direct reference to `Card.IsCanBePlacedOnField`.
