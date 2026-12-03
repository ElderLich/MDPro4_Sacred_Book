# Duel.IsChainDisablable

## Signature

```lua
Duel.IsChainDisablable(int chainc) -> bool
```

## Description

Checks whether chainc's effect can be negated.
While a Chain is resolving, this asks the core whether that Chain link can currently be disabled; outside Chain resolution it returns true.

## Related Functions

- [Duel.NegateEffect](/api/functions/Duel/NegateEffect)
- [Duel.IsChainDisabled](/api/functions/Duel/IsChainDisabled)
- [Duel.GetChainInfo](/api/functions/Duel/GetChainInfo)

## Parameters

- `chainc` `int`

## Returns

- `bool`

## Source

- [`libduel.cpp:5066`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5066)
- [`Define/def.lua:3468`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3468)
