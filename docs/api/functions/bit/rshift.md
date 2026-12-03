# bit.rshift

## Signature

```lua
bit.rshift(int a, int b) -> int
```

## Description

Returns a shifted right by b bits.

## Parameters

- `a` `int`
- `b` `int`

## Returns

- `int`

## Source

- [`Utilities/utility.lua:27`](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Utilities/utility.lua#L27)

## Used By

[Explore 9 Standard card scripts referencing `bit.rshift`](/tools/script-explorer?format=standard&mode=code&q=bit.rshift).

::: details Browse 9 matching cards

| Card | ID | Script | References |
| --- | ---: | --- | ---: |
| [Nekroz Kaleidoscope](/examples/cards/51124303) | `51124303` | [Scripts/c51124303.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c51124303.lua) | 1 |
| Super Critical | `51193716` | [Scripts/c51193716.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c51193716.lua) | 1 |
| S-Force Mystify | `4611341` | [Scripts/c4611341.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c4611341.lua) | 1 |
| Cairngorgon, Antiluminescent Knight | `21501505` | [Scripts/c21501505.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c21501505.lua) | 1 |
| Dueltaining | `19162134` | [Scripts/c19162134.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c19162134.lua) | 1 |
| Remote Rebirth | `54658815` | [Scripts/c54658815.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c54658815.lua) | 2 |
| Wattkinetic Puppeteer | `88392300` | [Scripts/c88392300.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c88392300.lua) | 1 |
| Dai Dance | `50696588` | [Scripts/c50696588.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c50696588.lua) | 1 |
| Dice Re-Roll | `83241722` | [Scripts/c83241722.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c83241722.lua) | 1 |

:::

## Script Examples

### Nekroz Kaleidoscope (`51124303`)

Source: [Scripts/c51124303.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c51124303.lua)

```lua
	if mlv==mc:GetLevel() then return false end
	local lv=c:GetLevel()
	return lv==bit.band(mlv,0xffff) or lv==bit.rshift(mlv,16)
end
function c51124303.filter(c,e,tp)
```

### Super Critical (`51193716`)

Source: [Scripts/c51193716.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c51193716.lua)

```lua
function s.checkdice(e,tp,eg,ep,ev,re,r,rp)
	local ct1=bit.band(ev,0xffff)
	local ct2=bit.rshift(ev,16)
	local dc={Duel.GetDiceResult()}
	local c=e:GetHandler()
```

### S-Force Mystify (`4611341`)

Source: [Scripts/c4611341.lua](https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/Scripts/c4611341.lua)

```lua
		local fd=Duel.SelectDisableField(tp,1,0,LOCATION_MZONE,0)
		Duel.Hint(HINT_ZONE,tp,fd)
		local nseq=math.log(bit.rshift(fd,16),2)
		Duel.MoveSequence(tc,nseq)
	end
```
