# RushDuel.AttachAttackNotChainTrap

Alias: `RD.AttachAttackNotChainTrap`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AttachAttackNotChainTrap(e, code, card, desc, reset, forced)
```

## Description

On card's attack declaration, shows code and blocks opposing Trap Card activations in the response chain. Returns the attack listener and a marker other Rush effects can check.

### Upstream source comment

```text
赋予: 攻击宣言时, 对方不能把陷阱卡发动
```


## Source

[`Rush/Utilities/RDAttach.lua:124`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L124)

```lua
function RushDuel.AttachAttackNotChainTrap(e, code, card, desc, reset, forced)
    local e1 = Effect.CreateEffect(e:GetHandler())
    e1:SetType(EFFECT_TYPE_SINGLE + EFFECT_TYPE_CONTINUOUS)
    e1:SetCode(EVENT_ATTACK_ANNOUNCE)
    if desc ~= nil then
        e1:SetDescription(desc)
        e1:SetProperty(EFFECT_FLAG_CLIENT_HINT)
    end
    e1:SetLabel(code)
    e1:SetOperation(RushDuel.AttackNotChainTrapOperation)
    e1:SetReset(reset)
    card:RegisterEffect(e1, forced)
    local e2 = RushDuel.CreateSingleEffect(e, desc, card, EFFECT_ATTACK_NOT_CHAIN_TRAP, nil, reset, forced)
    return e1, e2
end
```

## Used By

[Explore 6 Rush card scripts referencing `RushDuel.AttachAttackNotChainTrap`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.AttachAttackNotChainTrap).

::: details Browse 6 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Dragonic Force | `120246034` | [Rush/Scripts/c120246034.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120246034.lua) | 1 |
| Yurushima Warrior | `120140004` | [Rush/Scripts/c120140004.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120140004.lua) | 1 |
| CAN - Sp:D | `120217029` | [Rush/Scripts/c120217029.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120217029.lua) | 1 |
| Neutron Blast | `120283038` | [Rush/Scripts/c120283038.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120283038.lua) | 1 |
| Jointech Tosceratops | `120224001` | [Rush/Scripts/c120224001.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120224001.lua) | 1 |
| Harpie Lady 2 | `120247005` | [Rush/Scripts/c120247005.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120247005.lua) | 1 |

:::

## Script Examples

### Dragonic Force (`120246034`)

Source: [Rush/Scripts/c120246034.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120246034.lua)

```lua
		local tc=g:GetFirst()
		RD.AttachAtkDef(e,tc,900,0,RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END)
		RD.AttachAttackNotChainTrap(e,m,tc,aux.Stringid(m,2),RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END)
		RD.CanSelectAndSpecialSummon(aux.Stringid(m,1),aux.NecroValleyFilter(cm.spfilter),tp,LOCATION_GRAVE,0,1,1,nil,e,POS_FACEUP_DEFENSE)
	end)
```

### Yurushima Warrior (`120140004`)

Source: [Rush/Scripts/c120140004.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120140004.lua)

```lua
function cm.operation(e,tp,eg,ep,ev,re,r,rp)
	RD.SelectAndDoAction(aux.Stringid(m,1),cm.filter,tp,LOCATION_MZONE,0,1,1,nil,function(g)
		RD.AttachAttackNotChainTrap(e,m,g:GetFirst(),aux.Stringid(m,2),RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END)
	end)
end
```

### CAN - Sp:D (`120217029`)

Source: [Rush/Scripts/c120217029.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120217029.lua)

```lua
		local tc=g:GetFirst()
		RD.AttachAtkDef(e,tc,200,0,RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END)
		RD.AttachAttackNotChainTrap(e,m,tc,aux.Stringid(m,2),RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END)
	end)
end
```
