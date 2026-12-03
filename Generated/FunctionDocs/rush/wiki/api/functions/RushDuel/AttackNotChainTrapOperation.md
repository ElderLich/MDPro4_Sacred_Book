# RushDuel.AttackNotChainTrapOperation

Alias: `RD.AttackNotChainTrapOperation`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AttackNotChainTrapOperation(e, tp, eg, ep, ev, re, r, rp)
```

## Description

Shows the card code stored in the attack listener's label and installs the Trap Card restriction until the response chain ends.


## Source

[`Rush/Utilities/RDContinuous.lua:76`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDContinuous.lua#L76)

```lua
function RushDuel.AttackNotChainTrapOperation(e, tp, eg, ep, ev, re, r, rp)
    Duel.Hint(HINT_CARD, 0, e:GetLabel())
    Duel.SetChainLimitTillChainEnd(RushDuel.AttachAttackNotChainTrapLimit)
end
```
