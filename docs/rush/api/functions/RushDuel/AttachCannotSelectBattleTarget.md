# RushDuel.AttachCannotSelectBattleTarget

Alias: `RD.AttachCannotSelectBattleTarget`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.AttachCannotSelectBattleTarget(e, card, value, desc, reset, forced)
```

## Description

Registers and returns a restriction on card's choice of attack targets. The value callback identifies the monsters it cannot attack.

### Upstream source comment

```text
赋予: 不能选择攻击目标
```


## Source

[`Rush/Utilities/RDAttach.lua:178`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAttach.lua#L178)

```lua
function RushDuel.AttachCannotSelectBattleTarget(e, card, value, desc, reset, forced)
    return RushDuel.CreateSingleEffect(e, desc, card, EFFECT_CANNOT_SELECT_BATTLE_TARGET, value, reset, forced)
end
```

## Used By

[Explore 2 Rush card scripts referencing `RushDuel.AttachCannotSelectBattleTarget`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.AttachCannotSelectBattleTarget).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Beast Gear King Convoy Liogon | `120145031` | [Rush/Scripts/c120145031.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120145031.lua) | 1 |
| Shock Dragon | `120130021` | [Rush/Scripts/c120130021.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120130021.lua) | 1 |

## Script Examples

### Beast Gear King Convoy Liogon (`120145031`)

Source: [Rush/Scripts/c120145031.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120145031.lua)

```lua
		local reset2=RESET_EVENT+RESETS_STANDARD-RESET_TURN_SET+RESET_PHASE+PHASE_END
		RD.AttachAtkDef(e,c,atk,0,reset1)
		RD.AttachCannotSelectBattleTarget(e,c,cm.atlimit,aux.Stringid(m,2),reset2)
		RD.AttachCannotDirectAttack(e,c,aux.Stringid(m,3),reset2)
		RD.AttachAttackAll(e,c,1,aux.Stringid(m,4),reset1)
```

### Shock Dragon (`120130021`)

Source: [Rush/Scripts/c120130021.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120130021.lua)

```lua
	if c:IsFaceup() and c:IsRelateToEffect(e) then
		--Attack Limit
		RD.AttachCannotSelectBattleTarget(e,c,cm.atlimit,aux.Stringid(m,1),RESET_EVENT+RESETS_STANDARD-RESET_TURN_SET+RESET_PHASE+PHASE_END)
		RD.AttachCannotDirectAttack(e,c,aux.Stringid(m,2),RESET_EVENT+RESETS_STANDARD-RESET_TURN_SET+RESET_PHASE+PHASE_END)
	end
```
