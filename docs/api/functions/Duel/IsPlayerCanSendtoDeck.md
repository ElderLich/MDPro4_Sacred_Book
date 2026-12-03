# Duel.IsPlayerCanSendtoDeck

## Signature

```lua
Duel.IsPlayerCanSendtoDeck(int player, Card c) -> bool
```

## Description

Checks whether player can send cards to the Deck at all, or whether player can send c to the Deck.

## Parameters

- `player` `int`
- `c` `Card`

## Returns

- `bool`

## Source

- [`libduel.cpp:5062`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5062)
- [`Define/def.lua:3449`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3449)

## Used By

[Explore 1 Standard card script referencing `Duel.IsPlayerCanSendtoDeck`](/tools/script-explorer?format=standard&mode=code&q=Duel.IsPlayerCanSendtoDeck).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Ferret Flames | `31044787` | [Scripts/c31044787.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c31044787.lua) | 1 |

## Script Examples

### Ferret Flames (`31044787`)

Source: [Scripts/c31044787.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c31044787.lua)

```lua
end
function c31044787.filter(c,tp)
	return c:IsFaceup() and c:GetAttack()>0 and Duel.IsPlayerCanSendtoDeck(tp,c)
end
function c31044787.condition(e,tp,eg,ep,ev,re,r,rp)
```
