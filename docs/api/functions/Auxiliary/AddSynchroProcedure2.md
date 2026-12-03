# Auxiliary.AddSynchroProcedure2

## Signature

```lua
Auxiliary.AddSynchroProcedure2(Card c, [function|nil f1], [function|nil f2]) -> void
```

## Description

Backward-compatible helper for a Synchro Monster that uses exactly 1 Tuner and 1 non-Tuner material.
It calls Auxiliary.AddSynchroProcedure(c, f1, f2, 1, 1).

## Parameters

- `c` `Card`
- `f1` `function|nil` optional
- `f2` `function|nil` optional

## Source

- [`Utilities/procedure.lua:123`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/procedure.lua#L123)

## Guided Examples

Learn how to use this function in context:

- [Synchro Procedure Guide](/learn/synchro-procedure)

## Used By

The Standard card-script index contains no direct reference to `Auxiliary.AddSynchroProcedure2`.
