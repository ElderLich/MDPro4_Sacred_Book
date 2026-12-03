# Duel.IsPlayerCanSSet

## Signature

```lua
Duel.IsPlayerCanSSet(int player, [Card c]) -> bool
```

## Description

Checks whether player can Set Spell/Trap Cards at all, or whether player can Set c as a Spell/Trap Card.

## Parameters

- `player` `int`
- `c` `Card` optional

## Returns

- `bool`

## Source

- [`libduel.cpp:5053`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5053)
- [`Define/def.lua:3377`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3377)

## Used By

[Explore 2 Standard card scripts referencing `Duel.IsPlayerCanSSet`](/tools/script-explorer?format=standard&mode=code&q=Duel.IsPlayerCanSSet).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Silent Wolf Calupo | `15947754` | [Scripts/c15947754.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c15947754.lua) | 1 |
| Absolute King Back Jack | `60990740` | [Scripts/c60990740.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c60990740.lua) | 1 |

## Script Examples

### Silent Wolf Calupo (`15947754`)

Source: [Scripts/c15947754.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c15947754.lua)

```lua
	local tc=Duel.GetDecktopGroup(tp,1):GetFirst()
	if c:IsFaceup() and c:IsRelateToEffect(e) and Duel.GetLocationCount(tp,LOCATION_SZONE)>0
		and tc and tc:IsFacedown() and Duel.IsPlayerCanSSet(tp,tc) then
		Duel.DisableShuffleCheck()
		if tc:IsForbidden() then
```

### Absolute King Back Jack (`60990740`)

Source: [Scripts/c60990740.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c60990740.lua)

```lua
	if chk==0 then return Duel.IsPlayerCanDiscardDeck(tp,1)
		and Duel.GetLocationCount(tp,LOCATION_SZONE)>0
		and Duel.IsPlayerCanSSet(tp) end
end
function c60990740.operation(e,tp,eg,ep,ev,re,r,rp)
```
