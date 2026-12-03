# RushDuel.CreateCannotActivateTrapTurn

Alias: `RD.CreateCannotActivateTrapTurn`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CreateCannotActivateTrapTurn(e, desc, player, s_range, o_range)
```

## Description

Prevents the selected players from activating Trap Cards for the rest of the turn. Returns the activation restriction and the player marker checked by other Rush scripts.

### Upstream source comment

```text
创建限制: 整个回合, 不能发动陷阱卡
```


## Source

[`Rush/Utilities/RDLimit.lua:314`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDLimit.lua#L314)

```lua
function RushDuel.CreateCannotActivateTrapTurn(e, desc, player, s_range, o_range)
    local e1 = RushDuel.CreateCannotActivateMix(e, desc, player, s_range, o_range, RESET_PHASE + PHASE_END,
        function(e, re, tp)
            return re:IsHasType(EFFECT_TYPE_ACTIVATE) and re:IsActiveType(TYPE_TRAP)
        end)
    local e2 = Effect.CreateEffect(e:GetHandler())
    e2:SetType(EFFECT_TYPE_FIELD)
    e2:SetCode(EFFECT_PLAYER_CANNOT_ACTIVATE_TRAP)
    e2:SetProperty(EFFECT_FLAG_PLAYER_TARGET)
    e2:SetTargetRange(s_range, o_range)
    e2:SetReset(RESET_PHASE + PHASE_END)
    Duel.RegisterEffect(e2, player)
    return e1, e2
end
```

## Used By

[Explore 1 Rush card script referencing `RushDuel.CreateCannotActivateTrapTurn`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.CreateCannotActivateTrapTurn).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Triangle Ecstasy Spark | `120247013` | [Rush/Scripts/c120247013.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120247013.lua) | 1 |

## Script Examples

### Triangle Ecstasy Spark (`120247013`)

Source: [Rush/Scripts/c120247013.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120247013.lua)

```lua
		end)
		--Cannot Activate Trap
		RD.CreateCannotActivateTrapTurn(e,aux.Stringid(m,2),tp,0,1)
	end)
end
```
