# Auxiliary.SynchroRequireMaterialLimit

## Signature

```lua
Auxiliary.SynchroRequireMaterialLimit(Effect e, Card sc) -> bool
```

## Description

Applies the fallback material restriction when the registering player controls the Synchro Monster and the Lua mixed-material procedure has no active requirement cache.

## Parameters

- `e` `Effect`
- `sc` `Card`

## Returns

- `bool`

## Source

- [`Utilities/procedure.lua:2327`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/procedure.lua#L2327)

## Used By

The Standard card-script index contains no direct reference to `Auxiliary.SynchroRequireMaterialLimit`.
