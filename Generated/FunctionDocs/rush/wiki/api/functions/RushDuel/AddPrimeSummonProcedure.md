# RushDuel.AddPrimeSummonProcedure

Alias: `RD.AddPrimeSummonProcedure`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AddPrimeSummonProcedure(card, desc, attack, filter)
```

## Description

Registers and returns a one-Tribute Normal Summon procedure for a Level 7 or higher monster. The optional filter limits eligible Tributes and this procedure sets the summoned monster's base ATK to attack.

### Upstream source comment

```text
添加解放1只的妥协召唤手续 (改变原本攻击力)
```


## Source

[`Rush/Utilities/RDSummon.lua:175`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L175)

```lua
function RushDuel.AddPrimeSummonProcedure(card, desc, attack, filter)
    return RushDuel.AddSummonProcedureOne(card, desc, nil, filter, RushDuel.SummonAttackChangeOperation(attack))
end
```
