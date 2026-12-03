# RushDuel.ContinuousSummonNotChainTrap

Alias: `RD.ContinuousSummonNotChainTrap`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.ContinuousSummonNotChainTrap(card, flag, filter)
```

## Description

Registers three field effects that watch Normal and Special Summons matching filter. They block the opponent from activating Trap Cards in the response chain and use flag to carry a qualifying Summon across the end of a resolving chain. Returns the three effects.

### Upstream source comment

```text
永续效果: 召唤·特殊召唤时, 对方不能把陷阱卡发动
```


## Source

[`Rush/Utilities/RDContinuous.lua:20`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDContinuous.lua#L20)

::: details Read the full Lua implementation

```lua
function RushDuel.ContinuousSummonNotChainTrap(card, flag, filter)
	local e1 = Effect.CreateEffect(card)
	e1:SetType(EFFECT_TYPE_FIELD + EFFECT_TYPE_CONTINUOUS)
	e1:SetCode(EVENT_SUMMON_SUCCESS)
	e1:SetRange(LOCATION_MZONE)
	e1:SetCondition(function(e, tp, eg, ep, ev, re, r, rp)
        return eg:IsExists(filter, 1, nil, e, tp, eg, ep, ev, re, r, rp)
    end)
	e1:SetOperation(function(e, tp, eg, ep, ev, re, r, rp)
        if Duel.GetCurrentChain() == 0 then
            Duel.SetChainLimitTillChainEnd(RushDuel.AttachSummonNotChainTrapLimit)
        elseif Duel.GetCurrentChain() == 1 then
            local c=e:GetHandler()
            c:RegisterFlagEffect(flag,RESET_EVENT+RESETS_STANDARD,0,1)
            local e1 = Effect.CreateEffect(c)
            e1:SetType(EFFECT_TYPE_FIELD+EFFECT_TYPE_CONTINUOUS)
            e1:SetCode(EVENT_CHAINING)
            e1:SetOperation(function(e)
                e:GetHandler():ResetFlagEffect(flag)
                e:Reset()
            end)
            Duel.RegisterEffect(e1,tp)
        end
    end)
	card:RegisterEffect(e1)
	local e2=e1:Clone()
	e2:SetCode(EVENT_SPSUMMON_SUCCESS)
	card:RegisterEffect(e2)
	local e3=Effect.CreateEffect(card)
	e3:SetType(EFFECT_TYPE_FIELD + EFFECT_TYPE_CONTINUOUS)
	e3:SetCode(EVENT_CHAIN_END)
	e3:SetRange(LOCATION_MZONE)
	e3:SetOperation(function(e, tp, eg, ep, ev, re, r, rp)
        local c=e:GetHandler()
        if c:GetFlagEffect(flag) ~= 0 then
            Duel.SetChainLimitTillChainEnd(RushDuel.AttachSummonNotChainTrapLimit)
        end
        c:ResetFlagEffect(flag)
    end)
	card:RegisterEffect(e3)
    return e1, e2, e3
end
```

:::
