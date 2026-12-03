# RushDuel.IsPreviousAttackAbove

Alias: `RD.IsPreviousAttackAbove`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsPreviousAttackAbove(card, atk)
```

## Description

Checks whether previous on-field ATK is at least atk. A monster exactly at the threshold qualifies.

### Upstream source comment

```text
条件: 位置变化前的攻击力大于
```


## Source

[`Rush/Utilities/RDCondition.lua:230`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L230)

```lua
function RushDuel.IsPreviousAttackAbove(card, atk)
    return card:GetPreviousAttackOnField() >= atk
end
```

## Used By

[Explore 1 Rush card script referencing `RushDuel.IsPreviousAttackAbove`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.IsPreviousAttackAbove).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Dark Nebula | `120235059` | [Rush/Scripts/c120235059.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120235059.lua) | 1 |

## Script Examples

### Dark Nebula (`120235059`)

Source: [Rush/Scripts/c120235059.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120235059.lua)

```lua
		and RD.IsPreviousAttribute(c,ATTRIBUTE_DARK)
		and RD.IsPreviousRace(c,RACE_GALAXY)
		and RD.IsPreviousAttackAbove(c,1500)
end
function cm.spfilter(c,e,tp)
```
