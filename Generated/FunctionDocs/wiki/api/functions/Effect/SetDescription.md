# Effect.SetDescription

## Signature

```lua
Effect.SetDescription(Effect e, int desc) -> void
```

## Description

Sets e's description id, usually produced with Auxiliary.Stringid for card text choices.

## How To Use It

Descriptions are integer string ids, not raw text.

Most card scripts use `aux.Stringid(id,n)` to point at the nth string for that card:

```lua
e1:SetDescription(aux.Stringid(id,0))
```

Descriptions are commonly shown for optional triggers, selectable effects, and effects registered to Spell/Trap activations.

## Related Functions

- [Auxiliary.Stringid](/api/functions/Auxiliary/Stringid)
- [Duel.Hint](/api/functions/Duel/Hint)

## Parameters

- `e` `Effect`
- `desc` `int`

## Source

- [`libeffect.cpp:615`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libeffect.cpp#L615)
- [`Define/def.lua:3557`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3557)
