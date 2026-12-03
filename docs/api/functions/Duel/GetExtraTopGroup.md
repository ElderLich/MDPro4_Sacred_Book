# Duel.GetExtraTopGroup

## Signature

```lua
Duel.GetExtraTopGroup(int player, int count) -> Group
```

## Description

Returns a Group containing up to count cards from the top of player's Extra Deck, after the face-up Pendulum section.

## Parameters

- `player` `int`
- `count` `int`

## Returns

- `Group`

## Source

- [`libduel.cpp:4972`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4972)
- [`Define/def.lua:2717`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2717)

## Used By

[Explore 1 Standard card script referencing `Duel.GetExtraTopGroup`](/tools/script-explorer?format=standard&mode=code&q=Duel.GetExtraTopGroup).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Cynet Storm | `42461852` | [Scripts/c42461852.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c42461852.lua) | 1 |

## Script Examples

### Cynet Storm (`42461852`)

Source: [Scripts/c42461852.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c42461852.lua)

```lua
	Duel.ShuffleExtra(tp)
	Duel.ConfirmExtratop(tp,1)
	local tc=Duel.GetExtraTopGroup(tp,1):GetFirst()
	if tc:IsType(TYPE_LINK) and tc:IsRace(RACE_CYBERSE) then
		Duel.SpecialSummon(tc,0,tp,tp,false,false,POS_FACEUP)
```
