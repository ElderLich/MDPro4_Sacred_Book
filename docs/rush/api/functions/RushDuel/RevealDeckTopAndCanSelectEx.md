# RushDuel.RevealDeckTopAndCanSelectEx

Alias: `RD.RevealDeckTopAndCanSelectEx`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.RevealDeckTopAndCanSelectEx(player, count, exg, desc, hint, filter, min, max, ...)
```

## Description

Reveals the top cards, filters them, then adds exg to the choices without filtering it. Returns the selected cards and the unselected revealed cards. The second Group only contains Deck cards from the reveal.

### Upstream source comment

```text
操作: 翻开卡组并可以选择卡(包含额外的卡片组)
```


## Source

[`Rush/Utilities/RDAction.lua:470`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L470)

```lua
function RushDuel.RevealDeckTopAndCanSelectEx(player, count, exg, desc, hint, filter, min, max, ...)
    Duel.ConfirmDecktop(player, count)
    local g = Duel.GetDecktopGroup(player, count)
    local mg = g:Filter(filter, nil, ...)
    mg:Merge(exg)
    if #mg >= min then
        local sg = RushDuel.CanSelect(desc, hint, player, mg, nil, min, max)
        if sg and #sg > 0 then
            g:Sub(sg)
            return sg, g
        end
    end
    return Group.CreateGroup(), g
end
```

## Used By

[Explore 2 Rush card scripts referencing `RushDuel.RevealDeckTopAndCanSelectEx`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.RevealDeckTopAndCanSelectEx).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| One for One | `120307015` | [Rush/Scripts/c120307015.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120307015.lua) | 1 |
| Chaos Ceremonial Object | `120293040` | [Rush/Scripts/c120293040.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120293040.lua) | 1 |

## Script Examples

### One for One (`120307015`)

Source: [Rush/Scripts/c120307015.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120307015.lua)

```lua
	if Duel.GetFieldGroupCount(tp,LOCATION_DECK,0)<4 then return end
	local mg=Duel.GetMatchingGroup(aux.NecroValleyFilter(cm.spfilter),tp,LOCATION_GRAVE,0,nil,e,tp)
	local sg=RD.RevealDeckTopAndCanSelectEx(tp,4,mg,aux.Stringid(m,1),HINTMSG_SPSUMMON,cm.spfilter,1,1,e,tp)
	if sg:GetCount()>0 then
		Duel.SpecialSummon(sg,0,tp,tp,false,false,POS_FACEUP)
```

### Chaos Ceremonial Object (`120293040`)

Source: [Rush/Scripts/c120293040.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120293040.lua)

```lua
	if Duel.GetFieldGroupCount(tp,LOCATION_DECK,0)<3 then return end
	local mg=Duel.GetMatchingGroup(aux.NecroValleyFilter(cm.filter),tp,LOCATION_GRAVE,0,nil)
	local sg,g=RD.RevealDeckTopAndCanSelectEx(tp,3,mg,aux.Stringid(m,1),HINTMSG_ATOHAND,cm.filter,1,1)
	if sg:GetCount()>0 then
		Duel.DisableShuffleCheck()
```
