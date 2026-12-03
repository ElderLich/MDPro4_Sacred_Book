# Auxiliary.SelfEquipFilter

## Signature

```lua
Auxiliary.SelfEquipFilter(Card c, int id) -> bool
```

## Description

Returns true if c has a flag with id, used by Auxiliary.IsSelfEquip to identify cards equipped by their own effect.

## Parameters

- `c` `Card`
- `id` `int`

## Returns

- `bool` - true if c has the flag id.

## Source

- [`Utilities/utility.lua:1961`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/utility.lua#L1961)

## Used By

The Standard card-script index contains no direct reference to `Auxiliary.SelfEquipFilter`.
