# Duel.SetDiceResult

## Signature

```lua
Duel.SetDiceResult([int res1], [int res2], [int res3], [int res4], [int res5]) -> void
```

## Description

Sets the five stored dice-result slots; missing or out-of-range values are stored as 1.

## Parameters

- `res1` `int` optional
- `res2` `int` optional
- `res3` `int` optional
- `res4` `int` optional
- `res5` `int` optional

## Source

- [`libduel.cpp:5046`](https://github.com/Fluorohydride/ygopro-core/blob/5b97f8c4fb567c4e71716f5e11ba0e2a172b1981/libduel.cpp#L5046)
- [`Define/def.lua:3329`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Define/def.lua#L3329)

## Used By

[Explore 2 Standard card scripts referencing `Duel.SetDiceResult`](/tools/script-explorer?format=standard&mode=code&q=Duel.SetDiceResult).

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| Number 67: Pair-a-Dice Smasher | `35772782` | [Scripts/c35772782.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c35772782.lua) | 1 |
| That Six | `39454112` | [Scripts/c39454112.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c39454112.lua) | 1 |

## Script Examples

### Number 67: Pair-a-Dice Smasher (`35772782`)

Source: [Scripts/c35772782.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c35772782.lua)

```lua
		end
		dc[ac]=7
		Duel.SetDiceResult(table.unpack(dc))
	end
end
```

### That Six (`39454112`)

Source: [Scripts/c39454112.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c39454112.lua)

```lua
		if dc[ac]==1 or dc[ac]==3 or dc[ac]==5 then dc[ac]=6
		else dc[ac]=1 end
		Duel.SetDiceResult(table.unpack(dc))
	end
end
```
