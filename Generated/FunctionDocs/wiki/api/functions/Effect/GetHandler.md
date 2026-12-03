# Effect.GetHandler

## Signature

```lua
Effect.GetHandler(Effect e) -> Card|nil
```

## Description

Returns the card currently handling e. For an ordinary single-card effect, this is the card it was registered on. A newly created ordinary effect has no handler until registration.

## How To Use It

In Junk Changer's operation, `e:GetHandler()` retrieves the monster carrying the Summon trigger. `Duel.GetFirstTarget()` retrieves the selected monster. The script creates the Level modifier using the first card and registers it on the second. [Junk Changer's operation](https://github.com/Fluorohydride/ygopro-scripts/blob/032545d1b1911be036e1017202eba4fdca112fe7/c1006081.lua#L34-L50)

## Related Functions

- [Effect.GetOwner](/api/functions/Effect/GetOwner)
- [Card.RegisterEffect](/api/functions/Card/RegisterEffect)

## Parameters

- `e` `Effect`

## Returns

- `Card|nil` - Current handler, or nil for an ordinary effect with no handler.

## Source

- [`libeffect.cpp:643`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libeffect.cpp#L643)
- [`Define/def.lua:3719`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3719)
