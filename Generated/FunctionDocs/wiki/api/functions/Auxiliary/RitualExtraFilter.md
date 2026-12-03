# Auxiliary.RitualExtraFilter

## Signature

```lua
Auxiliary.RitualExtraFilter(Card c, function f) -> bool
```

## Description

Graveyard Ritual Material filter; c must be a Level monster accepted by f and able to be banished.

## Parameters

- `c` `Card`
- `f` `function`

## Returns

- `bool` - true if c is valid extra Graveyard Ritual Material.

## Source

- [`Utilities/procedure.lua:1837`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/procedure.lua#L1837)
