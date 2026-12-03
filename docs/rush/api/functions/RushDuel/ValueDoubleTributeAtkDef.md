# RushDuel.ValueDoubleTributeAtkDef

Alias: `RD.ValueDoubleTributeAtkDef`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.ValueDoubleTributeAtkDef(attack, defense, ignore)
```

## Description

Builds a double-Tribute value callback that compares the summon candidate's ATK and DEF with the supplied values. A nil ATK or DEF omits that comparison.

### Upstream source comment

```text
效果值: 双重解放 攻击力/守备力
```


## Source

[`Rush/Utilities/RDValue.lua:77`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDValue.lua#L77)

```lua
function RushDuel.ValueDoubleTributeAtkDef(attack, defense, ignore)
    return RushDuel.ValueDoubleTributeMix(ignore, nil, nil, nil, nil, nil, attack, defense)
end
```

## Used By

[Explore 1 Rush card script referencing `RushDuel.ValueDoubleTributeAtkDef`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.ValueDoubleTributeAtkDef).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Green-Eyes Star Cat | `120235015` | [Rush/Scripts/c120235015.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120235015.lua) | 1 |

## Script Examples

### Green-Eyes Star Cat (`120235015`)

Source: [Rush/Scripts/c120235015.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120235015.lua)

```lua
end
--Draw
cm.trival=RD.ValueDoubleTributeAtkDef(nil,200)
function cm.costfilter(c)
	return c:IsRace(RACE_BEAST+RACE_WARRIOR) and RD.IsDefense(c,200) and c:IsAbleToGraveAsCost()
```
