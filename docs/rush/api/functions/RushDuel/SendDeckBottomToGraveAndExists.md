# RushDuel.SendDeckBottomToGraveAndExists

Alias: `RD.SendDeckBottomToGraveAndExists`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.SendDeckBottomToGraveAndExists(player, card_count, filter, count, expect)
```

## Description

Sends up to card_count cards from the bottom of player's Deck to the GY by effect without a shuffle check. Returns whether cards moved and the operated Group passes the optional filter and count.

### Upstream source comment

```text
操作: 从卡组下面把卡送去墓地
```


## Source

[`Rush/Utilities/RDAction.lua:308`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDAction.lua#L308)

```lua
function RushDuel.SendDeckBottomToGraveAndExists(player, card_count, filter, count, expect)
    local dg = RushDuel.GetDeckBottomGroup(player, card_count)
    if #dg == 0 then
        return false
    end
    Duel.DisableShuffleCheck()
    return Duel.SendtoGrave(dg, REASON_EFFECT) ~= 0 and RushDuel.IsOperatedGroupExists(filter, count, expect)
end
```

## Used By

[Explore 2 Rush card scripts referencing `RushDuel.SendDeckBottomToGraveAndExists`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.SendDeckBottomToGraveAndExists).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Iris the Rare Shadow Flower | `120228018` | [Rush/Scripts/c120228018.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120228018.lua) | 1 |
| Necromaid Carriage | `120294018` | [Rush/Scripts/c120294018.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120294018.lua) | 1 |

## Script Examples

### Iris the Rare Shadow Flower (`120228018`)

Source: [Rush/Scripts/c120228018.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120228018.lua)

```lua
		if not Duel.IsPlayerCanDiscardDeck(tp,1) then return end
		Duel.BreakEffect()
		if RD.SendDeckBottomToGraveAndExists(tp,1,cm.exfilter,1,nil) then
			RD.CanSelectAndSpecialSummon(aux.Stringid(m,1),aux.NecroValleyFilter(cm.spfilter),tp,LOCATION_GRAVE,0,1,1,nil,e,POS_FACEUP)
		end
```

### Necromaid Carriage (`120294018`)

Source: [Rush/Scripts/c120294018.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120294018.lua)

```lua
end
function cm.operation(e,tp,eg,ep,ev,re,r,rp)
	if RD.SendDeckBottomToGraveAndExists(tp,1) then
		local tc=Duel.GetOperatedGroup():GetFirst()
		if tc:IsRace(RACE_ZOMBIE) and tc:IsLocation(LOCATION_GRAVE)
```
