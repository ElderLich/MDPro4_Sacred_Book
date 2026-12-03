# Duel.NegateEffect

## Signature

```lua
Duel.NegateEffect(int chainc, [bool forced]) -> bool
```

## Description

Attempts to negate the effect of a Chain Link without necessarily negating its activation, and returns true if the effect was successfully negated.
Use this for text such as "negate that effect". The optional forced argument requests a forced disable.
Use Duel.NegateActivation for activation negation and Duel.NegateSummon for Summon negation; those are different game events.

## How To Use It

Use this during resolution for effects that negate the effect of a Chain Link without treating the activation as negated.

```lua
if Duel.NegateEffect(ev) then
    -- follow-up that requires the effect to be negated
end
```

The optional `forced` argument is passed to the core disable-chain check. Activation-negation cards should usually use `Duel.NegateActivation` instead.

## Related Functions

- [Duel.IsChainDisablable](/api/functions/Duel/IsChainDisablable)
- [Duel.NegateActivation](/api/functions/Duel/NegateActivation)
- [Duel.GetChainInfo](/api/functions/Duel/GetChainInfo)

## Parameters

- `chainc` `int` - Chain Link number whose effect should be negated.
- `forced` `bool` optional - Optional forced-disable request.

## Returns

- `bool` - true if the Chain Link's effect was negated; false if it cannot be negated or the negation fails.

## Source

- [`libduel.cpp:4934`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4934)
- [`Define/def.lua:2471`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2471)
