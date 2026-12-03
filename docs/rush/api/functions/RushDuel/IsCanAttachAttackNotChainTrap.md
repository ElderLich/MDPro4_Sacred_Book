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

## Used By

[Explore 2 Rush card scripts referencing `RushDuel.IsCanAttachAttackNotChainTrap`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.IsCanAttachAttackNotChainTrap).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Yurushima Warrior | `120140004` | [Rush/Scripts/c120140004.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120140004.lua) | 1 |
| Neutron Blast | `120283038` | [Rush/Scripts/c120283038.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120283038.lua) | 1 |

## Script Examples

### Yurushima Warrior (`120140004`)

Source: [Rush/Scripts/c120140004.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120140004.lua)

```lua
end
function cm.filter(c)
	return c:IsFaceup() and c:IsRace(RACE_WARRIOR) and RD.IsCanAttachAttackNotChainTrap(c)
end
function cm.condition(e,tp,eg,ep,ev,re,r,rp)
```

### Neutron Blast (`120283038`)

Source: [Rush/Scripts/c120283038.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120283038.lua)

```lua
function cm.filter(c)
	return c:IsFaceup() and c:IsCode(list[1])
		and (RD.IsCanAttachAttackNotChainTrap(c) or RD.IsCanAttachExtraAttackMonster(c,2))
end
function cm.condition(e,tp,eg,ep,ev,re,r,rp)
```
