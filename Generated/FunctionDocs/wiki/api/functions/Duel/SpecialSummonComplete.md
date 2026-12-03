# Duel.SpecialSummonComplete

## Signature

```lua
Duel.SpecialSummonComplete() -> int
```

## Description

Completes a batch of successful Duel.SpecialSummonStep calls, raises the Summon events, and returns the number of completed Summons.

## How To Use It

Use this after a batch of successful `Duel.SpecialSummonStep` calls.

```lua
if Duel.SpecialSummonStep(tc,0,tp,tp,false,false,POS_FACEUP) then
    Duel.SpecialSummonComplete()
end
```

Without the complete call, the step Summons do not finish their event handling correctly.

## Related Functions

- [Duel.SpecialSummonStep](/api/functions/Duel/SpecialSummonStep)
- [Duel.SpecialSummon](/api/functions/Duel/SpecialSummon)

## Returns

- `int`

## Source

- [`libduel.cpp:4879`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4879)
- [`Define/def.lua:2085`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2085)
