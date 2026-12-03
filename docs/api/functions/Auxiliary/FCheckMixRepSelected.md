# Auxiliary.FCheckMixRepSelected

## Signature

```lua
Auxiliary.FCheckMixRepSelected(Card c, ... any) -> bool
```

## Description

Selection-recursion helper for mixed-repeat Fusion Materials; it delegates to Auxiliary.FCheckMixRepTemplate using the selected-material condition.

## Parameters

- `c` `Card`
- `...` `any`

## Returns

- `bool` - true if the selected-material recursion can succeed.

## Source

- [`Utilities/procedure.lua:1148`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/procedure.lua#L1148)

## Used By

The Standard card-script index contains no direct reference to `Auxiliary.FCheckMixRepSelected`.
