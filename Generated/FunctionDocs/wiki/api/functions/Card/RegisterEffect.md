# Card.RegisterEffect

## Signature

```lua
Card.RegisterEffect(Card c, Effect e, [bool forced]) -> int|nil
```

## Description

Registers e on c and makes c its handler. On success the return value is the effect's field ID.
An effect that already has a handler returns -1. A registration rejected by the card can return 0. If c is unaffected by the current reason effect and forced is false, the call returns no value.

## How To Use It

Choose the receiver based on which card should carry the effect. Junk Changer uses `c:RegisterEffect(e1)` for its own Summon trigger. In that trigger's operation, it creates a fresh Level modifier and calls `tc:RegisterEffect(e1)` on the targeted monster. Later checks on that modifier's handler refer to `tc`. [Junk Changer](https://github.com/Fluorohydride/ygopro-scripts/blob/032545d1b1911be036e1017202eba4fdca112fe7/c1006081.lua)

## Related Functions

- [Effect.CreateEffect](/api/functions/Effect/CreateEffect)
- [Effect.Clone](/api/functions/Effect/Clone)
- [Effect.GetHandler](/api/functions/Effect/GetHandler)
- [Duel.RegisterEffect](/api/functions/Duel/RegisterEffect)

## Parameters

- `c` `Card`
- `e` `Effect`
- `forced` `bool` optional

## Returns

- `int|nil` - Field ID on success. A boolean test also accepts 0 and -1 in Lua.

## Source

- [`libcard.cpp:3606`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3606)
- [`Define/def.lua:1074`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1074)
