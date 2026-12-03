# Duel.BreakEffect

## Signature

```lua
Duel.BreakEffect() -> void
```

## Description

Separates the current resolving effect into a later timing window, then raises EVENT_BREAK_EFFECT.
Use this when card text says to do one action, then do another action afterward, so later triggers do not see both actions as simultaneous.
Do not use this for simultaneous damage/recovery batches; those use stepped Duel.Damage or Duel.Recover calls followed by Duel.RDComplete.

## How To Use It

Use this between sequential parts of one resolving effect when later timing should see the first part before the next part happens.

```lua
if Duel.Destroy(tc,REASON_EFFECT)>0 then
    Duel.BreakEffect()
    Duel.Damage(1-tp,500,REASON_EFFECT)
end
```

Do not use it for simultaneous damage/recovery. Simultaneous LP batches use stepped `Duel.Damage` or `Duel.Recover` plus `Duel.RDComplete()`.

## Related Functions

- [Duel.Damage](/api/functions/Duel/Damage)
- [Duel.Recover](/api/functions/Duel/Recover)
- [Duel.SetOperationInfo](/api/functions/Duel/SetOperationInfo)

## Source

- [`libduel.cpp:4931`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4931)
- [`Define/def.lua:2454`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2454)
