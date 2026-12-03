# RushDuel.CostSendMZoneToDeckTopOrBottom

Alias: `RD.CostSendMZoneToDeckTopOrBottom`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.CostSendMZoneToDeckTopOrBottom(filter, min, max, top_desc, bottom_desc, except_self, set_label_before, set_object_before, set_label_after, set_object_after)
```

## Description

Builds a cost that selects matching cards in the player's Monster Zone, shows the selection and offers the supplied top/bottom options. The choice applies to the whole selected group.

### Upstream source comment

```text
代价: 让怪兽返回卡组上面或下面
```


## Source

[`Rush/Utilities/RDCost.lua:401`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCost.lua#L401)

```lua
function RushDuel.CostSendMZoneToDeckTopOrBottom(filter, min, max, top_desc, bottom_desc, except_self, set_label_before,
    set_object_before, set_label_after, set_object_after)
    return RushDuel.CostSendMatchToDeckTopOrBottom(filter, LOCATION_MZONE, min, max, except_self, top_desc, bottom_desc,
        true, false, set_label_before, set_object_before, set_label_after, set_object_after)
end
```

## Used By

[Explore 1 Rush card script referencing `RushDuel.CostSendMZoneToDeckTopOrBottom`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.CostSendMZoneToDeckTopOrBottom).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Executie Break! | `120231042` | [Rush/Scripts/c120231042.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120231042.lua) | 1 |

## Script Examples

### Executie Break! (`120231042`)

Source: [Rush/Scripts/c120231042.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120231042.lua)

```lua
	return Duel.GetAttacker():IsControler(1-tp)
end
cm.cost=RD.CostSendMZoneToDeckTopOrBottom(cm.costfilter,1,1,aux.Stringid(m,1),aux.Stringid(m,2))
function cm.activate(e,tp,eg,ep,ev,re,r,rp)
	if Duel.NegateAttack() and Duel.IsExistingMatchingCard(cm.exfilter,tp,LOCATION_MZONE,0,1,nil) then
```
