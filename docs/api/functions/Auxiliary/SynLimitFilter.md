# Auxiliary.SynLimitFilter

## Signature

```lua
Auxiliary.SynLimitFilter(Card c, function|nil f, Effect e, Card syncard) -> bool
```

## Description

Returns true when limiter function f exists and rejects c for syncard.

## Parameters

- `c` `Card`
- `f` `function|nil`
- `e` `Effect`
- `syncard` `Card`

## Returns

- `bool` - true if f rejects c.

## Source

- [`Utilities/procedure.lua:158`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/procedure.lua#L158)

## Used By

The Standard card-script index contains no direct reference to `Auxiliary.SynLimitFilter`.
