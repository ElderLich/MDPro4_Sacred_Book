# RushDuel.ContinuousAttackNotChainTrap

Alias: `RD.ContinuousAttackNotChainTrap`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.ContinuousAttackNotChainTrap(card)
```

## Description

Registers and returns an attack-declaration listener on card. When this card attacks, the opponent cannot activate a Trap Card in that response chain.

### Upstream source comment

```text
永续效果: 攻击宣言时, 对方不能把陷阱卡发动
```


## Source

[`Rush/Utilities/RDContinuous.lua:67`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDContinuous.lua#L67)

```lua
function RushDuel.ContinuousAttackNotChainTrap(card)
    local e1 = Effect.CreateEffect(card)
    e1:SetType(EFFECT_TYPE_SINGLE + EFFECT_TYPE_CONTINUOUS)
    e1:SetCode(EVENT_ATTACK_ANNOUNCE)
    e1:SetLabel(card:GetOriginalCode())
    e1:SetOperation(RushDuel.AttackNotChainTrapOperation)
    card:RegisterEffect(e1)
    return e1
end
```

## Used By

[Explore 9 Rush card scripts referencing `RushDuel.ContinuousAttackNotChainTrap`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.ContinuousAttackNotChainTrap).

::: details Browse 9 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Ancient Gear Megaton Golem | `120283030` | [Rush/Scripts/c120283030.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120283030.lua) | 1 |
| Master Up-Drake | `120310040` | [Rush/Scripts/c120310040.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120310040.lua) | 1 |
| Ancient Gear Powered Soldier | `120271006` | [Rush/Scripts/c120271006.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120271006.lua) | 1 |
| Abyssal Dragon Lord Abyss Poseidra | `120239014` | [Rush/Scripts/c120239014.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120239014.lua) | 1 |
| Ancient Gear Gadjiltron Baena | `120272019` | [Rush/Scripts/c120272019.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120272019.lua) | 1 |
| Ancient Gear Tyranno | `120271005` | [Rush/Scripts/c120271005.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120271005.lua) | 1 |
| Ancient Gear Golem | `120271004` | [Rush/Scripts/c120271004.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120271004.lua) | 1 |
| Ancient Gear Beast | `120271007` | [Rush/Scripts/c120271007.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120271007.lua) | 1 |
| Ancient Gear Soldier | `120271008` | [Rush/Scripts/c120271008.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120271008.lua) | 1 |

:::

## Script Examples

### Ancient Gear Megaton Golem (`120283030`)

Source: [Rush/Scripts/c120283030.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120283030.lua)

```lua
	RD.CreateFusionSummonFlag(c,20283030)
	-- Cannot Activate
	local e1=RD.ContinuousAttackNotChainTrap(c)
	--Attack Twice
	local e2=Effect.CreateEffect(c)
```

### Master Up-Drake (`120310040`)

Source: [Rush/Scripts/c120310040.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120310040.lua)

```lua
	c:RegisterEffect(e1)
	-- Cannot Activate
	local e2=RD.ContinuousAttackNotChainTrap(c)
	e2:SetCondition(cm.condition1)
	--Atk Up
```

### Ancient Gear Powered Soldier (`120271006`)

Source: [Rush/Scripts/c120271006.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120271006.lua)

```lua
	c:RegisterEffect(e1)
	-- Cannot Activate
	local e2=RD.ContinuousAttackNotChainTrap(c)
	--Continuous Effect
	RD.AddContinuousEffect(c,e1,e2)
```
