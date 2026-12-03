# RushDuel.IsCanAttachAttackNotChainTrap

Alias: `RD.IsCanAttachAttackNotChainTrap`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsCanAttachAttackNotChainTrap(card)
```

## Description

Allows the grant when the opponent can activate Traps in battle, the card lacks an attack ban, and it has no existing Rush grant barring Trap responses to its attack.

### Upstream source comment

```text
条件: 可否赋予效果 - 攻击宣言时, 对方不能把陷阱卡发动
```


## Source

[`Rush/Utilities/RDCondition.lua:345`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L345)

```lua
function RushDuel.IsCanAttachAttackNotChainTrap(card)
    local player = 1 - card:GetControler()
    return RushDuel.IsPlayerCanActivateTrapBattle(player) and RushDuel.IsCanAttack(card) and not RushDuel.IsHasAttachEffect(card, EFFECT_ATTACK_NOT_CHAIN_TRAP)
end
```
