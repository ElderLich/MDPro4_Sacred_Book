# Card.IsSummonLocation

## Signature

```lua
Card.IsSummonLocation(Card c, int loc) -> bool
```

## Description

Checks whether c's recorded Summon location contains loc. This reads the Summon information, not c's current location.

## Parameters

- `c` `Card` - Card whose recorded Summon location is checked.
- `loc` `int` - Location mask to test against the stored Summon location, such as LOCATION_EXTRA or LOCATION_GRAVE.

## Returns

- `bool` - True if any bit in loc is present in c's recorded Summon location.

## Source

- [`libcard.cpp:3560`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3560)
- [`Define/def.lua:796`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L796)
