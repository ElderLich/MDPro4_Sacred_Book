# RushDuel.IsAnnounceType

Alias: `RD.IsAnnounceType`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.IsAnnounceType(card)
```

## Description

Compares the card's type with the current chain link's target parameter. The Rush announcement uses 0 for Monster, 1 for Spell and 2 for Trap.

### Upstream source comment

```text
条件: 是宣言的种类
```


## Source

[`Rush/Utilities/RDCondition.lua:86`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDCondition.lua#L86)

```lua
function RushDuel.IsAnnounceType(card)
    local announce = Duel.GetChainInfo(0, CHAININFO_TARGET_PARAM)
    return (announce == 0 and card:IsType(TYPE_MONSTER)) or (announce == 1 and card:IsType(TYPE_SPELL)) or (announce == 2 and card:IsType(TYPE_TRAP))
end
```

## Used By

[Explore 4 Rush card scripts referencing `RushDuel.IsAnnounceType`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.IsAnnounceType).

::: details Browse 4 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| High-Speed Machine ENG | `120304012` | [Rush/Scripts/c120304012.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120304012.lua) | 1 |
| Reporter Wars Scoopies \[L\] | `120304007` | [Rush/Scripts/c120304007.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120304007.lua) | 1 |
| Happy Journal | `120304048` | [Rush/Scripts/c120304048.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120304048.lua) | 1 |
| Reporter Lilim | `120304011` | [Rush/Scripts/c120304011.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120304011.lua) | 1 |

:::

## Script Examples

### High-Speed Machine ENG (`120304012`)

Source: [Rush/Scripts/c120304012.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120304012.lua)

```lua
	Duel.ConfirmDecktop(1-tp,1)
	local tc=Duel.GetDecktopGroup(1-tp,1):GetFirst()
	if RD.IsAnnounceType(tc) then
		RD.CanSelectAndDoAction(aux.Stringid(m,1),HINTMSG_ATOHAND,aux.NecroValleyFilter(cm.thfilter),tp,LOCATION_GRAVE,0,1,1,nil,function(g)
			if RD.SendToHandAndExists(g,e,tp,REASON_EFFECT) then
```

### Reporter Wars Scoopies [L] (`120304007`)

Source: [Rush/Scripts/c120304007.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120304007.lua)

```lua
	Duel.ConfirmDecktop(1-tp,1)
	local tc=Duel.GetDecktopGroup(1-tp,1):GetFirst()
	if RD.IsAnnounceType(tc) then
		if Duel.Recover(tp,400,REASON_EFFECT)~=0 and RD.IsMaximumMode(e:GetHandler()) then
			RD.CanSelectAndDoAction(aux.Stringid(m,1),HINTMSG_DESTROY,nil,tp,0,LOCATION_ONFIELD,1,1,nil,function(g)
```

### Happy Journal (`120304048`)

Source: [Rush/Scripts/c120304048.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120304048.lua)

```lua
	if Duel.GetFieldGroupCount(tp,0,LOCATION_DECK)<2 then return end
	Duel.ConfirmDecktop(1-tp,2)
	local ct=Duel.GetDecktopGroup(1-tp,2):FilterCount(RD.IsAnnounceType,nil)
	if ct>0 then
		Duel.Draw(tp,ct,REASON_EFFECT)
```
