# RushDuel.TargetAnnounceType

Alias: `RD.TargetAnnounceType`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.TargetAnnounceType(player)
```

## Description

Asks the player to declare Monster, Spell or Trap with Duel.AnnounceType, then stores its result in the current chain link's target parameter for filters such as RD.IsAnnounceType.

### Upstream source comment

```text
对玩家效果: 宣言卡片的种类（怪兽·魔法·陷阱）
```


## Source

[`Rush/Utilities/RDTarget.lua:29`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDTarget.lua#L29)

```lua
function RushDuel.TargetAnnounceType(player)
    Duel.SetTargetParam(Duel.AnnounceType(player))
end
```

## Used By

[Explore 4 Rush card scripts referencing `RushDuel.TargetAnnounceType`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.TargetAnnounceType).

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
function cm.target(e,tp,eg,ep,ev,re,r,rp,chk)
	if chk==0 then return Duel.GetFieldGroupCount(tp,0,LOCATION_DECK)>0 end
	RD.TargetAnnounceType(tp)
end
function cm.operation(e,tp,eg,ep,ev,re,r,rp)
```

### Reporter Wars Scoopies [L] (`120304007`)

Source: [Rush/Scripts/c120304007.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120304007.lua)

```lua
function cm.target(e,tp,eg,ep,ev,re,r,rp,chk)
	if chk==0 then return Duel.GetFieldGroupCount(tp,0,LOCATION_DECK)>0 end
	RD.TargetAnnounceType(tp)
	Duel.SetOperationInfo(0,CATEGORY_RECOVER,nil,0,tp,400)
end
```

### Happy Journal (`120304048`)

Source: [Rush/Scripts/c120304048.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120304048.lua)

```lua
function cm.target(e,tp,eg,ep,ev,re,r,rp,chk)
	if chk==0 then return Duel.GetFieldGroupCount(tp,0,LOCATION_DECK)>1 end
	RD.TargetAnnounceType(tp)
end
function cm.activate(e,tp,eg,ep,ev,re,r,rp)
```
