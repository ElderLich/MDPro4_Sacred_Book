# Duel.GetBattledCount

## Signature

```lua
Duel.GetBattledCount(int player) -> int
```

## Description

Returns how many battles player has conducted in the current Battle Phase tracking state.

## Parameters

- `player` `int`

## Returns

- `int`

## Source

- [`libduel.cpp:5074`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5074)
- [`Define/def.lua:3514`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3514)

## Used By

[Explore 1 Standard card script referencing `Duel.GetBattledCount`](/tools/script-explorer?format=standard&mode=code&q=Duel.GetBattledCount).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Zap Mustung | `29951323` | [Scripts/c29951323.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c29951323.lua) | 2 |

## Script Examples

### Zap Mustung (`29951323`)

Source: [Scripts/c29951323.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c29951323.lua)

```lua
end
function c29951323.limittg(e,c,tp)
	return Duel.GetTurnPlayer()==tp and Duel.GetActivityCount(tp,ACTIVITY_SPSUMMON)>=Duel.GetBattledCount(tp)
end
function c29951323.countcon1(e)
```
