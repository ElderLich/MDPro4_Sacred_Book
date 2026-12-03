# Duel.GetTurnCount

## Signature

```lua
Duel.GetTurnCount([int player]) -> int
```

## Description

Returns the current turn count.
With no player argument, this returns the duel-wide turn number; with player 0 or 1, it returns that player's personal turn count.

## Parameters

- `player` `int` optional

## Returns

- `int`

## Source

- [`libduel.cpp:4854`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L4854)
- [`Define/def.lua:1866`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L1866)

## Used By

[Explore 235 Standard card scripts referencing `Duel.GetTurnCount`](/tools/script-explorer?format=standard&mode=code&q=Duel.GetTurnCount).

::: details Browse 24 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Astrograph Sorcerer](/examples/cards/76794549) | `76794549` | [Scripts/c76794549.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c76794549.lua) | 1 |
| [PSY-Framelord Zeta](/examples/cards/37192109) | `37192109` | [Scripts/c37192109.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c37192109.lua) | 2 |
| [The Gaze of Timaeus](/examples/cards/22283204) | `22283204` | [Scripts/c22283204.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c22283204.lua) | 2 |
| [D/D/D/D Super-Dimensional Sovereign Emperor Zero Paradox](/examples/cards/97417863) | `97417863` | [Scripts/c97417863.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c97417863.lua) | 2 |
| K9-EW Special Release Experiment | `26585784` | [Scripts/c26585784.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c26585784.lua) | 2 |
| Soul of the Supreme King | `92428405` | [Scripts/c92428405.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c92428405.lua) | 2 |
| Fusion Destiny | `52947044` | [Scripts/c52947044.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c52947044.lua) | 2 |
| Frightfur March | `74416026` | [Scripts/c74416026.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c74416026.lua) | 2 |
| Ghoti Fury | `65898344` | [Scripts/c65898344.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c65898344.lua) | 2 |
| The Weather Painter Moonbow | `95515518` | [Scripts/c95515518.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c95515518.lua) | 2 |
| Flashforce Sword | `50849686` | [Scripts/c50849686.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c50849686.lua) | 2 |
| Purrelyeap!? | `82983267` | [Scripts/c82983267.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c82983267.lua) | 2 |
| Raider's Knight | `28781003` | [Scripts/c28781003.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c28781003.lua) | 2 |
| CXyz N.As.Ch. Knight | `61374414` | [Scripts/c61374414.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c61374414.lua) | 2 |
| Mekk-Knight Purple Nightfall | `28692962` | [Scripts/c28692962.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c28692962.lua) | 2 |
| Unchained Firelord of Yama | `94014327` | [Scripts/c94014327.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c94014327.lua) | 1 |
| Destiny HERO - Doom Overlord | `62542673` | [Scripts/c62542673.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c62542673.lua) | 2 |
| Bunny Ear Enthusiast | `39643167` | [Scripts/c39643167.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c39643167.lua) | 2 |
| Marincess Cascade | `27012990` | [Scripts/c27012990.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c27012990.lua) | 2 |
| Sloppy Stasher Squirrel | `42081767` | [Scripts/c42081767.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c42081767.lua) | 2 |
| Sauravis, Dragon Sage of the Voiceless Voice | `88284599` | [Scripts/c88284599.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c88284599.lua) | 2 |
| Dangers of the Divine | `22082432` | [Scripts/c22082432.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c22082432.lua) | 2 |
| Snake-Eyes Vengeance Dragon | `79415624` | [Scripts/c79415624.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c79415624.lua) | 2 |
| Reptia Egg | `81782101` | [Scripts/c81782101.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c81782101.lua) | 2 |

:::

## Script Examples

### Astrograph Sorcerer (`76794549`)

Source: [Scripts/c76794549.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c76794549.lua)

```lua
	if not c:IsRelateToEffect(e) then return end
	if Duel.SpecialSummon(c,0,tp,tp,false,false,POS_FACEUP)~=0 then
		local g=Duel.GetMatchingGroup(c76794549.thfilter1,tp,0x70,0x70,nil,tp,Duel.GetTurnCount())
		if g:GetCount()>0 and Duel.SelectYesNo(tp,aux.Stringid(76794549,4)) then
			Duel.BreakEffect()
```

### PSY-Framelord Zeta (`37192109`)

Source: [Scripts/c37192109.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c37192109.lua)

```lua
		if Duel.GetTurnPlayer()==tp and Duel.GetCurrentPhase()==PHASE_STANDBY then
			e1:SetReset(RESET_PHASE+PHASE_STANDBY+RESET_SELF_TURN,2)
			e1:SetValue(Duel.GetTurnCount())
		else
			e1:SetReset(RESET_PHASE+PHASE_STANDBY+RESET_SELF_TURN)
```

### The Gaze of Timaeus (`22283204`)

Source: [Scripts/c22283204.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c22283204.lua)

```lua
			e1:SetCountLimit(1)
			e1:SetLabelObject(sc)
			e1:SetLabel(Duel.GetTurnCount()+1)
			e1:SetCondition(s.rmcon(fid))
			e1:SetOperation(s.rmop)
```
