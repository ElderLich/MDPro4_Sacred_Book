# Effect.Clone

## Signature

```lua
Effect.Clone(Effect e) -> Effect
```

## Description

Copies e's owner, settings and callbacks into a separate Effect with no handler. Set any values that differ, then register the clone. The original keeps its own configuration.

## How To Use It

Junk Changer uses the same target and operation for its Normal and Special Summon triggers. Having registered the first trigger for `EVENT_SUMMON_SUCCESS`, it copies the configured effect, changes one event code and registers the copy:

```lua
local e2=e1:Clone()
e2:SetCode(EVENT_SPSUMMON_SUCCESS)
c:RegisterEffect(e2)
```

Both triggers retain the original card-code count limit, so either summon can trigger the effect and both share the same once-per-turn use. [Junk Changer's initial effects](https://github.com/Fluorohydride/ygopro-scripts/blob/032545d1b1911be036e1017202eba4fdca112fe7/c1006081.lua#L4-L17)

## Related Functions

- [Effect.CreateEffect](/api/functions/Effect/CreateEffect)
- [Card.RegisterEffect](/api/functions/Card/RegisterEffect)
- [Effect.SetCountLimit](/api/functions/Effect/SetCountLimit)

## Parameters

- `e` `Effect`

## Returns

- `Effect`

## Source

- [`libeffect.cpp:612`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libeffect.cpp#L612)
- [`Define/def.lua:3543`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3543)
