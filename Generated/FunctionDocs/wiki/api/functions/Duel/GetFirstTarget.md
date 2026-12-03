# Duel.GetFirstTarget

## Signature

```lua
Duel.GetFirstTarget() -> Card|nil
```

## Description

Returns the first target card currently recorded for the resolving Chain.
If multiple target cards were recorded, the remaining target cards are returned as additional values in recorded order.
For effects that target several cards and affect only the remaining valid targets, Duel.GetTargetsRelateToChain is usually clearer.

## How To Use It

Use this during resolution when the effect selected exactly one target card.

The binding returns all stored Chain targets as Lua return values; scripts commonly keep the first one when the effect selected exactly one card.
Always check that the returned card still exists and is still related to the resolving effect before moving, destroying, equipping, or changing it:

```lua
local tc=Duel.GetFirstTarget()
if tc and tc:IsRelateToEffect(e) then
    Duel.SendtoHand(tc,nil,REASON_EFFECT)
end
```

For multiple targets, use `Duel.GetTargetsRelateToChain()` when you need the group of targets that are still related to the resolving Chain.

## Related Functions

- [Duel.SelectTarget](/api/functions/Duel/SelectTarget)
- [Card.IsRelateToEffect](/api/functions/Card/IsRelateToEffect)
- [Duel.GetTargetsRelateToChain](/api/functions/Duel/GetTargetsRelateToChain)

## Returns

- `Card|nil` - First recorded target card, followed by any additional target cards as extra Lua return values. No value is returned when the current Chain has no target cards.

## Source

- [`libduel.cpp:4953`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4953)
- [`Define/def.lua:2623`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2623)
