# Effect.CreateEffect

## Signature

```lua
Effect.CreateEffect(Card c) -> Effect
```

## Description

Creates an unregistered Effect owned by c. Configure its type, code and callbacks, then use Card.RegisterEffect or Duel.RegisterEffect to register it.

## How To Use It

Junk Changer's Level modifier is created with `Effect.CreateEffect(c)`, where `c` is Junk Changer. The operation sets its type, code, reset and value, then calls `tc:RegisterEffect(e1)` on the selected monster. This gives the modifier Junk Changer as its owner and the monster whose Level changes as its handler. [Junk Changer's operation](https://github.com/Fluorohydride/ygopro-scripts/blob/032545d1b1911be036e1017202eba4fdca112fe7/c1006081.lua#L34-L50)

## Related Functions

- [Card.RegisterEffect](/api/functions/Card/RegisterEffect)
- [Effect.Clone](/api/functions/Effect/Clone)
- [Duel.RegisterEffect](/api/functions/Duel/RegisterEffect)

## Parameters

- `c` `Card`

## Returns

- `Effect`

## Source

- [`libeffect.cpp:610`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libeffect.cpp#L610)
- [`Define/def.lua:3534`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3534)
