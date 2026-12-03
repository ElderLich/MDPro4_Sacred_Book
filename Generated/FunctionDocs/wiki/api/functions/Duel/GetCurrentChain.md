# Duel.GetCurrentChain

## Signature

```lua
Duel.GetCurrentChain() -> int
```

## Description

Returns the number of Chain Links currently stored in the active Chain.
Use Duel.GetChainInfo to inspect a specific Chain Link; this function only returns the current Chain size.

## How To Use It

Use this when a condition or operation needs the current Chain length.

```lua
if Duel.GetCurrentChain()>0 then
    -- a Chain is currently being built or resolved
end
```

For data about a specific Chain Link, use `Duel.GetChainInfo` instead of treating the count as the data itself.

## Related Functions

- [Duel.GetChainInfo](/api/functions/Duel/GetChainInfo)
- [Duel.CheckTiming](/api/functions/Duel/CheckTiming)
- [Duel.IsChainSolving](/api/functions/Duel/IsChainSolving)

## Returns

- `int`

## Source

- [`libduel.cpp:4949`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4949)
- [`Define/def.lua:2578`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2578)
