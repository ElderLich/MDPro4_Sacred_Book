# Duel.GetDiceResult

## Signature

```lua
Duel.GetDiceResult() -> int,int,int,int,int
```

## Description

Returns the five stored dice-result slots for the current dice event.

## Returns

- `int` - First dice result.
- `int` - Second dice result.
- `int` - Third dice result.
- `int` - Fourth dice result.
- `int` - Fifth dice result.

## Source

- [`libduel.cpp:5044`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5044)
- [`Define/def.lua:3317`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3317)

## Used By

[Explore 3 Standard card scripts referencing `Duel.GetDiceResult`](/tools/script-explorer?format=standard&mode=code&q=Duel.GetDiceResult).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Super Critical | `51193716` | [Scripts/c51193716.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c51193716.lua) | 1 |
| Number 67: Pair-a-Dice Smasher | `35772782` | [Scripts/c35772782.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c35772782.lua) | 1 |
| That Six | `39454112` | [Scripts/c39454112.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c39454112.lua) | 1 |

## Script Examples

### Super Critical (`51193716`)

Source: [Scripts/c51193716.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c51193716.lua)

```lua
	local ct1=bit.band(ev,0xffff)
	local ct2=bit.rshift(ev,16)
	local dc={Duel.GetDiceResult()}
	local c=e:GetHandler()
	if s.hasone(dc,1,ct1) then
```

### Number 67: Pair-a-Dice Smasher (`35772782`)

Source: [Scripts/c35772782.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c35772782.lua)

```lua
		Duel.Hint(HINT_CARD,0,35772782)
		e:GetHandler():RegisterFlagEffect(35772782,RESET_EVENT+RESETS_STANDARD+RESET_PHASE+PHASE_END,0,1)
		local dc={Duel.GetDiceResult()}
		local ac=1
		local ct=(ev&0xff)+(ev>>16&0xff)
```

### That Six (`39454112`)

Source: [Scripts/c39454112.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c39454112.lua)

```lua
	if Duel.SelectYesNo(tp,aux.Stringid(39454112,0)) then
		Duel.Hint(HINT_CARD,0,39454112)
		local dc={Duel.GetDiceResult()}
		local ac=1
		local ct=(ev&0xff)+(ev>>16&0xff)
```
