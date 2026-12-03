# Duel.RockPaperScissors

## Signature

```lua
Duel.RockPaperScissors([bool repeat]) -> int
```

## Description

Runs the Rock-Paper-Scissors selector and returns the winning player; repeat defaults to true.

## Parameters

- `repeat` `bool` optional - default: true

## Returns

- `int` - Winning player.

## Source

- [`libduel.cpp:5042`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5042)
- [`Define/def.lua:3301`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3301)

## Used By

[Explore 1 Standard card script referencing `Duel.RockPaperScissors`](/tools/script-explorer?format=standard&mode=code&q=Duel.RockPaperScissors).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Transmission Gear | `58297729` | [Scripts/c58297729.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c58297729.lua) | 1 |

## Script Examples

### Transmission Gear (`58297729`)

Source: [Scripts/c58297729.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c58297729.lua)

```lua
	if not a:IsRelateToBattle() or not d:IsRelateToBattle() then return end
	if a:IsControler(1-tp) then a,d=d,a end
	local res=Duel.RockPaperScissors()
	if res==tp then
		Duel.Remove(d,POS_FACEDOWN,REASON_RULE)
```
