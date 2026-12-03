# Auxiliary.LExtraFilter

## Signature

```lua
Auxiliary.LExtraFilter(Card c, function|nil f, Card lc, int tp) -> bool
```

## Description

Extra Link Material filter for hand, Spell & Trap Zone, or opponent-field cards granted by EFFECT_EXTRA_LINK_MATERIAL.

## Parameters

- `c` `Card`
- `f` `function|nil`
- `lc` `Card`
- `tp` `int`

## Returns

- `bool` - true if c can be used through an extra Link Material effect.

## Source

- [`Utilities/procedure.lua:2142`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/procedure.lua#L2142)

## Used By

The Standard card-script index contains no direct reference to `Auxiliary.LExtraFilter`.
