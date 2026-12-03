# RushDuel.IsPreviousAttack

Alias: `RD.IsPreviousAttack`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsPreviousAttack(card, atk)
```

## Description

Tests whether the card's previous on-field ATK equals atk.

### Upstream source comment

```text
条件: 位置变化前的攻击力
```


## Source

[`Rush/Utilities/RDCondition.lua:226`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L226)

```lua
function RushDuel.IsPreviousAttack(card, atk)
    return card:GetPreviousAttackOnField() == atk
end
```

## Used By

[Explore 1 Rush card script referencing `RushDuel.IsPreviousAttack`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.IsPreviousAttack).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Collapsing Chairs | `120150041` | [Rush/Scripts/c120150041.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120150041.lua) | 1 |

## Script Examples

### Collapsing Chairs (`120150041`)

Source: [Rush/Scripts/c120150041.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120150041.lua)

```lua
		and c:IsPreviousPosition(POS_FACEUP_ATTACK)
		and RD.IsPreviousAttribute(c,ATTRIBUTE_DARK)
		and RD.IsPreviousAttack(c,0)
end
function cm.desfilter(c)
```
