# RushDuel.AddHealthySummonProcedure

Alias: `RD.AddHealthySummonProcedure`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AddHealthySummonProcedure(card, desc, attack)
```

## Description

Registers and returns a no-Tribute Normal Summon procedure for a Level 5 or higher monster. Summoning this way sets its base ATK to attack in the Monster Zone.

### Upstream source comment

```text
添加不用解放的妥协召唤手续 (改变原本攻击力)
```


## Source

[`Rush/Utilities/RDSummon.lua:170`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L170)

```lua
function RushDuel.AddHealthySummonProcedure(card, desc, attack)
    return RushDuel.AddSummonProcedureZero(card, desc, nil, RushDuel.SummonAttackChangeOperation(attack))
end
```
