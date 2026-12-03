# RushDuel.SendDeckTopToGraveAndSelect

Alias: `RD.SendDeckTopToGraveAndSelect`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SendDeckTopToGraveAndSelect(player, count, hint, filter, min, max, ...)
```

## Description

Sends count cards from the top of the Deck to the GY by effect and selects matches from the operated Group. Returns the selection and the unselected operated cards. Include a GY-location test if redirection matters.

### Upstream source comment

```text
操作: 从卡组上面把卡送去墓地, 并选择被送去墓地的卡片
```


## Source

[`Rush/Utilities/RDAction.lua:485`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L485)

```lua
function RushDuel.SendDeckTopToGraveAndSelect(player, count, hint, filter, min, max, ...)
    if Duel.DiscardDeck(player, count, REASON_EFFECT) ~= 0 then
        local g = Duel.GetOperatedGroup()
        local mg = g:Filter(filter, nil, ...)
        if #mg >= min then
            local sg = RushDuel.Select(hint, player, mg, nil, false, min, max)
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

[Explore 2 Rush card scripts referencing `RushDuel.SendDeckTopToGraveAndSelect`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.SendDeckTopToGraveAndSelect).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| The Player Returning Alive | `120305036` | [Rush/Scripts/c120305036.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120305036.lua) | 1 |
| Pliage's Clustering Stars | `120305024` | [Rush/Scripts/c120305024.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120305024.lua) | 1 |

## Script Examples

### The Player Returning Alive (`120305036`)

Source: [Rush/Scripts/c120305036.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120305036.lua)

```lua
end
function cm.activate(e,tp,eg,ep,ev,re,r,rp)
	local sg=RD.SendDeckTopToGraveAndSelect(tp,3,HINTMSG_ATOHAND,aux.NecroValleyFilter(cm.thfilter1),1,1)
	if sg:GetCount()>0 then
		Duel.BreakEffect()
```

### Pliage's Clustering Stars (`120305024`)

Source: [Rush/Scripts/c120305024.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120305024.lua)

```lua
end
function cm.activate(e,tp,eg,ep,ev,re,r,rp)
	local sg=RD.SendDeckTopToGraveAndSelect(tp,3,HINTMSG_ATOHAND,aux.NecroValleyFilter(cm.thfilter),2,2)
	if sg:GetCount()>0 then
		Duel.BreakEffect()
```
