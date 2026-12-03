# RushDuel.IsPreviousLevel

Alias: `RD.IsPreviousLevel`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsPreviousLevel(card, level)
```

## Description

Checks the previous on-field Level for exact equality. Read it when the effect cares about the monster as it existed on the field.

### Upstream source comment

```text
条件: 位置变化前的等级
```


## Source

[`Rush/Utilities/RDCondition.lua:214`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L214)

```lua
function RushDuel.IsPreviousLevel(card, level)
    return card:GetPreviousLevelOnField() == level
end
```

## Used By

[Explore 1 Rush card script referencing `RushDuel.IsPreviousLevel`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.IsPreviousLevel).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Executie Emergency! | `120231040` | [Rush/Scripts/c120231040.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120231040.lua) | 1 |

## Script Examples

### Executie Emergency! (`120231040`)

Source: [Rush/Scripts/c120231040.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120231040.lua)

```lua
--Activate
function cm.confilter(c,tp,rp)
	return c:IsPreviousPosition(POS_FACEUP) and RD.IsPreviousLevel(c,6)
		and RD.IsPreviousControler(c,tp) and c:IsPreviousLocation(LOCATION_MZONE)
		and ((rp==1-tp and c:IsReason(REASON_EFFECT)) or c==Duel.GetAttackTarget())
```
