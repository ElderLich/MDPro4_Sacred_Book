# Auxiliary.SynMixHandFilter

## Signature

```lua
Auxiliary.SynMixHandFilter(Card c, int tp, Card syncard) -> bool
```

## Description

Returns true for a hand material that is being used because another card enables it, rather than by its own extra Synchro Material effect.

## Parameters

- `c` `Card`
- `tp` `int`
- `syncard` `Card`

## Returns

- `bool` - true if c is a hand material enabled by another card.

## Source

- [`Utilities/procedure.lua:380`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/procedure.lua#L380)

## Used By

The Standard card-script index contains no direct reference to `Auxiliary.SynMixHandFilter`.
