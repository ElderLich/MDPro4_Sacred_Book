# Effect.CheckCountLimit

## Signature

```lua
Effect.CheckCountLimit(Effect e, int p) -> bool
```

## Description

Checks whether e's count limit is still available for player p.
Normal activation checks already use the core count-limit check; this helper is mainly for scripts that manually inspect another Effect object.
If a custom helper spends the count manually, pair this with Effect.UseCountLimit.

## How To Use It

Use this when a script helper needs to test whether an Effect still has count available for a player before manually spending it.

```lua
if e:CheckCountLimit(tp) then
    e:UseCountLimit(tp)
end
```

Ordinary activated effects usually let the engine manage the count limit. Reach for this only when the script manually controls a custom branch or helper procedure.

## Related Functions

- [Effect.SetCountLimit](/api/functions/Effect/SetCountLimit)
- [Effect.UseCountLimit](/api/functions/Effect/UseCountLimit)

## Parameters

- `e` `Effect` - Effect whose remaining count is checked.
- `p` `int` - Player whose local or shared count map is checked.

## Returns

- `bool` - True if e has no exhausted count limit for p; false when the count is already spent.

## Source

- [`libeffect.cpp:663`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libeffect.cpp#L663)
- [`Define/def.lua:3832`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3832)

## Guided Examples

Learn how to use this function in context:

- [Count Limits And Once Per Turn](/learn/count-limits)

## Used By

[Explore 1 Standard card script referencing `Effect.CheckCountLimit`](/tools/script-explorer?format=standard&mode=code&q=Effect.CheckCountLimit).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Xyz Block | `44487250` | [Scripts/c44487250.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c44487250.lua) | 1 |

## Script Examples

### Xyz Block (`44487250`)

Source: [Scripts/c44487250.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c44487250.lua)

```lua
			for _,te in ipairs(fromhand_effects) do
				local cost=te:GetCost()
				if te:CheckCountLimit(tp) and (not cost or cost(te,tp,eg,ep,ev,re,r,rp,0,e)) then
					table.insert(available_fromhand_effects,te)
				end
```
