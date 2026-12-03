# RushDuel.GetTributeCount

Alias: `RD.GetTributeCount`. Requires the matching Rush Duel Lua bootstrap.

## Signature

```lua
RushDuel.GetTributeCount(card)
```

## Description

Returns the procedure's required Tribute count using its zero-, one-, two- or three-Tribute marker. Without a marker, uses the monster's current Level to return zero through Level 4, one through Level 6, or two above Level 6.

### Upstream source comment

```text
获取召唤的解放数量
```


## Source

[`Rush/Utilities/RDSummon.lua:214`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Utilities/RDSummon.lua#L214)

::: details Read the full Lua implementation

```lua
function RushDuel.GetTributeCount(card)
    if card:IsSummonType(SUMMON_VALUE_ZERO) then
        return 0
    elseif card:IsSummonType(SUMMON_VALUE_ONE) then
        return 1
    elseif card:IsSummonType(SUMMON_VALUE_TWO) then
        return 2
    elseif card:IsSummonType(SUMMON_VALUE_THREE) then
        return 3
    elseif card:IsLevelBelow(4) then
        return 0
    elseif card:IsLevelBelow(6) then
        return 1
    else
        return 2
    end
end
```

:::

## Used By

[Explore 1 Rush card script referencing `RushDuel.GetTributeCount`](/tools/script-explorer?format=rush&mode=code&q=RushDuel.GetTributeCount).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Behemoth the King of All Animals | `120238002` | [Rush/Scripts/c120238002.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120238002.lua) | 1 |

## Script Examples

### Behemoth the King of All Animals (`120238002`)

Source: [Rush/Scripts/c120238002.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Rush/Scripts/c120238002.lua)

```lua
end
function cm.target(e,tp,eg,ep,ev,re,r,rp,chk)
	local ct=RD.GetTributeCount(e:GetHandler())
	if chk==0 then return ct>0 and Duel.IsExistingMatchingCard(cm.thfilter,tp,LOCATION_GRAVE,0,ct,nil) end
	e:SetLabel(ct)
```
