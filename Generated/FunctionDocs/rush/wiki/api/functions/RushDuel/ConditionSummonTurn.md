# RushDuel.ConditionSummonTurn

Alias: `RD.ConditionSummonTurn`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.ConditionSummonTurn(Effect e) -> bool
```

## Description

Condition callback for an effect usable during the turn its handler was Normal Summoned. It calls RD.IsSummonTurn on the handler and requires the Normal Summon reason, turn status and Rush summon-turn flag.

## Parameters

- `e` `Effect` — Effect whose handler was Normal Summoned.

## Returns

- `bool`: Whether the handler satisfies the Normal Summon turn requirement.

## Example

```lua
-- Royal Rebel's Blues (c120109004.lua) restricts its ignition effect this way.
e1:SetCondition(RD.ConditionSummonTurn)
```

## Source

[`Rush/Utilities/RDCondition.lua:436`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L436)

```lua
function RushDuel.ConditionSummonTurn(e)
	return RushDuel.IsSummonTurn(e:GetHandler())
end
```
