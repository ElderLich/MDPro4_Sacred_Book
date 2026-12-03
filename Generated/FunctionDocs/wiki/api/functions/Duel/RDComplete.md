# Duel.RDComplete

## Signature

```lua
Duel.RDComplete() -> void
```

## Description

Completes reserved step damage/recover processing after Duel.Damage or Duel.Recover is called with is_step=true.
Call this once after all stepped LP changes in the batch have been queued.

## How To Use It

Use this after one or more stepped `Duel.Damage` or `Duel.Recover` calls.

```lua
Duel.Damage(tp,500,REASON_EFFECT,true)
Duel.Damage(1-tp,500,REASON_EFFECT,true)
Duel.RDComplete()
```

Without this call, the reserved damage/recovery batch is not completed. Use ordinary sequential calls, often separated by `Duel.BreakEffect()`, when the card text wants one action and then another.

## Related Functions

- [Duel.Damage](/api/functions/Duel/Damage)
- [Duel.Recover](/api/functions/Duel/Recover)

## Source

- [`libduel.cpp:4907`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4907)
- [`Define/def.lua:2306`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2306)
