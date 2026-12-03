# Duel.ConfirmExtratop

## Signature

```lua
Duel.ConfirmExtratop(int player, int count) -> void
```

## Description

Reveals count cards from the top of player's Extra Deck to the client, skipping face-up Pendulum cards tracked at the Extra Deck top.

## Parameters

- `player` `int`
- `count` `int`

## Source

- [`libduel.cpp:4895`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4895)
- [`Define/def.lua:2210`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2210)

## Used By

[Explore 1 Standard card script referencing `Duel.ConfirmExtratop`](/tools/script-explorer?format=standard&mode=code&q=Duel.ConfirmExtratop).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Cynet Storm | `42461852` | [Scripts/c42461852.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c42461852.lua) | 1 |

## Script Examples

### Cynet Storm (`42461852`)

Source: [Scripts/c42461852.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c42461852.lua)

```lua
		or Duel.GetMatchingGroupCount(Card.IsFacedown,tp,LOCATION_EXTRA,0,nil)==0 then return end
	Duel.ShuffleExtra(tp)
	Duel.ConfirmExtratop(tp,1)
	local tc=Duel.GetExtraTopGroup(tp,1):GetFirst()
	if tc:IsType(TYPE_LINK) and tc:IsRace(RACE_CYBERSE) then
```
