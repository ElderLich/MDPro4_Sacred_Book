# RushDuel.SendDeckTopToGraveAndCanSelectGroup

Alias: `RD.SendDeckTopToGraveAndCanSelectGroup`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SendDeckTopToGraveAndCanSelectGroup(player, count, desc, hint, filter, check, min, max, ...)
```

## Description

Sends the top cards first, then offers an optional subgroup satisfying filter, check and the size limits. Returns the selection and the remaining operated cards, or two empty Groups if nothing moved.

### Upstream source comment

```text
操作: 从卡组上面把卡送去墓地, 并可以选择被送去墓地的卡片 (子卡片组)
```


## Source

[`Rush/Utilities/RDAction.lua:517`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L517)

```lua
function RushDuel.SendDeckTopToGraveAndCanSelectGroup(player, count, desc, hint, filter, check, min, max, ...)
    if Duel.DiscardDeck(player, count, REASON_EFFECT) ~= 0 then
        local g = Duel.GetOperatedGroup()
        local mg = g:Filter(filter, nil, ...)
        if #mg >= min then
            local sg = RushDuel.CanSelect(desc, hint, player, mg, check, min, max, ...)
            if sg and #sg > 0 then
                g:Sub(sg)
                return sg, g
            end
        end
        return Group.CreateGroup(), g
    end
    return Group.CreateGroup(), Group.CreateGroup()
end
```

## Used By

[Explore 2 Rush card scripts referencing `RushDuel.SendDeckTopToGraveAndCanSelectGroup`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.SendDeckTopToGraveAndCanSelectGroup).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Reminiscence of the Epic Tale | `120272054` | [Rush/Scripts/c120272054.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120272054.lua) | 1 |
| OuTerverSe Jumble Recovery | `120290040` | [Rush/Scripts/c120290040.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120290040.lua) | 1 |

## Script Examples

### Reminiscence of the Epic Tale (`120272054`)

Source: [Rush/Scripts/c120272054.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120272054.lua)

```lua
end
function cm.activate(e,tp,eg,ep,ev,re,r,rp)
	local sg,og=RD.SendDeckTopToGraveAndCanSelectGroup(tp,4,aux.Stringid(m,1),HINTMSG_ATOHAND,aux.NecroValleyFilter(cm.thfilter),cm.check,1,2)
	if sg:GetCount()>0 then
		Duel.BreakEffect()
```

### OuTerverSe Jumble Recovery (`120290040`)

Source: [Rush/Scripts/c120290040.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120290040.lua)

```lua
end
function cm.activate(e,tp,eg,ep,ev,re,r,rp)
	local sg,og=RD.SendDeckTopToGraveAndCanSelectGroup(tp,3,aux.Stringid(m,1),HINTMSG_ATOHAND,aux.NecroValleyFilter(cm.thfilter),cm.check,1,2)
	if sg:GetCount()>0 then
		Duel.BreakEffect()
```
