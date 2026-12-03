# RushDuel.ConditionSummonOrSpecialSummonMainPhase

Alias: `RD.ConditionSummonOrSpecialSummonMainPhase`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.ConditionSummonOrSpecialSummonMainPhase(Effect e) -> bool
```

## Description

Condition callback for an effect usable in the Main Phase in which its handler was Normal or Special Summoned. The Rush bootstrap records that phase on a successful summon and resets the marker at the end of the Main Phase.

## Parameters

- `e` `Effect` — Effect whose handler is checked.

## Returns

- `bool`: Whether its summon reason, turn status and Main Phase marker match.

## Example

```lua
-- Cyber Search Dragon (c120109022.lua) gates its revival effect on its own summon.
e1:SetCondition(RD.ConditionSummonOrSpecialSummonMainPhase)
```

## Source

[`Rush/Utilities/RDCondition.lua:440`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L440)

```lua
function RushDuel.ConditionSummonOrSpecialSummonMainPhase(e)
	return RushDuel.IsSummonOrSpecialSummonMainPhase(e:GetHandler())
end
```
