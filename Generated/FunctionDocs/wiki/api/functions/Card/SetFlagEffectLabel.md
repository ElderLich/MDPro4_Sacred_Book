# Card.SetFlagEffectLabel

## Signature

```lua
Card.SetFlagEffectLabel(Card c, int code, int label) -> bool
```

## Description

Sets the first matching flag effect label for code on c to label and returns whether a flag effect was found.

## Parameters

- `c` `Card` - Card whose matching flag effect is updated.
- `code` `int` - Flag-effect code to find.
- `label` `int` - New integer label stored on the first matching flag effect.

## Returns

- `bool` - True if a matching flag effect was updated; false if none exists.

## Source

- [`libcard.cpp:3613`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3613)
- [`Define/def.lua:1135`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1135)
