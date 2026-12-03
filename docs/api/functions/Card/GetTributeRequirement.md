# Card.GetTributeRequirement

## Signature

```lua
Card.GetTributeRequirement(Card c) -> int,int
```

## Description

Returns the minimum and maximum Tribute counts for Normal Summoning c.

## Parameters

- `c` `Card`

## Returns

- `int` - Minimum Tribute count.
- `int` - Maximum Tribute count.

## Source

- [`libcard.cpp:3710`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libcard.cpp#L3710)
- [`Define/def.lua:1775`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1775)

## Guided Examples

Learn how to use this function in context:

- [Tribute Summon Materials](/learn/tribute-summon-materials)

## Used By

[Explore 9 Standard card scripts referencing `Card.GetTributeRequirement`](/tools/script-explorer?format=standard&mode=code&q=Card.GetTributeRequirement).

::: details Browse 9 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Union Activation | `38527680` | [Scripts/c38527680.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c38527680.lua) | 2 |
| Quick Summon | `10086952` | [Scripts/c10086952.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c10086952.lua) | 2 |
| Condemned Darklord | `35306215` | [Scripts/c35306215.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c35306215.lua) | 1 |
| Leo Wizard the Dark Fiend | `55423549` | [Scripts/c55423549.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c55423549.lua) | 1 |
| Floowandereeze and the Unexplored Winds | `55521751` | [Scripts/c55521751.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c55521751.lua) | 1 |
| Mausoleum of the Emperor | `80921533` | [Scripts/c80921533.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c80921533.lua) | 3 |
| Tribute Burial | `80230510` | [Scripts/c80230510.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c80230510.lua) | 1 |
| Ancient Gear Castle | `92001300` | [Scripts/c92001300.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c92001300.lua) | 1 |
| Kaiser Colosseum | `35059553` | [Scripts/c35059553.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c35059553.lua) | 1 |

:::

## Script Examples

### Union Activation (`38527680`)

Source: [Scripts/c38527680.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c38527680.lua)

```lua
end
function s.thfilter2(c,e,tp)
	local minc,maxc=c:GetTributeRequirement()
	return c:IsAttackAbove(3000) and c:IsSummonable(true,nil) and c:IsSummonableCard() and c:IsAbleToHand() and s.sunthfilter(c,e,tp,minc,maxc) and Duel.IsPlayerCanSummon(tp,SUMMON_TYPE_ADVANCE,c)
end
```

### Quick Summon (`10086952`)

Source: [Scripts/c10086952.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c10086952.lua)

```lua
end
function s.thfilter2(c,e,tp)
	local minc,maxc=c:GetTributeRequirement()
	return c:IsLevelAbove(5) and (c:IsSummonable(true,nil) or c:IsMSetable(true,nil))
		and c:IsSummonableCard() and c:IsAbleToHand() and s.sunthfilter(c,e,tp,minc,maxc)
```

### Condemned Darklord (`35306215`)

Source: [Scripts/c35306215.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c35306215.lua)

```lua
end
function c35306215.ottg(e,c)
	local mi,ma=c:GetTributeRequirement()
	return mi<=2 and ma>=2 and c:IsRace(RACE_FAIRY)
end
```
