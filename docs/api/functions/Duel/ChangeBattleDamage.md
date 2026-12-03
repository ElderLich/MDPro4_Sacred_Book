# Duel.ChangeBattleDamage

## Signature

```lua
Duel.ChangeBattleDamage(int player, int value, [bool check]) -> void
```

## Description

Changes player battle damage for the current battle to value.
When check is true or omitted, existing 0 battle damage is left unchanged.

## Parameters

- `player` `int`
- `value` `int`
- `check` `bool` optional - default: true

## Source

- [`libduel.cpp:4927`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4927)
- [`Define/def.lua:2436`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L2436)

## Used By

[Explore 3 Standard card scripts referencing `Duel.ChangeBattleDamage`](/tools/script-explorer?format=standard&mode=code&q=Duel.ChangeBattleDamage).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Starving Venemy Dragon](/examples/cards/93729065) | `93729065` | [Scripts/c93729065.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c93729065.lua) | 1 |
| Ancient City - Rainbow Ruins | `34487429` | [Scripts/c34487429.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c34487429.lua) | 1 |
| Odd-Eyes Pendulum Dragon | `16178681` | [Scripts/c16178681.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c16178681.lua) | 1 |

## Script Examples

### Starving Venemy Dragon (`93729065`)

Source: [Scripts/c93729065.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c93729065.lua)

```lua
	if Duel.SelectYesNo(tp,aux.Stringid(93729065,3)) then
		Duel.Hint(HINT_CARD,0,93729065)
		Duel.ChangeBattleDamage(tp,0)
		e:GetHandler():RegisterFlagEffect(93729066,RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END,0,1)
	end
```

### Ancient City - Rainbow Ruins (`34487429`)

Source: [Scripts/c34487429.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c34487429.lua)

```lua
function c34487429.rdop(e,tp,eg,ep,ev,re,r,rp)
	if Duel.SelectEffectYesNo(tp,e:GetHandler()) then
		Duel.ChangeBattleDamage(tp,math.floor(ev/2))
		e:GetHandler():RegisterFlagEffect(34487429,RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END,0,1)
	end
```

### Odd-Eyes Pendulum Dragon (`16178681`)

Source: [Scripts/c16178681.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c16178681.lua)

```lua
	if Duel.SelectYesNo(tp,aux.Stringid(16178681,2)) then
		Duel.Hint(HINT_CARD,0,16178681)
		Duel.ChangeBattleDamage(tp,0)
		Duel.RegisterFlagEffect(tp,16178681,RESET_PHASE+PHASE_END,0,1)
	end
```
